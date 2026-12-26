"""Answer customer security questionnaires from a workspace's evidence.

Pipeline (from the grc-questionnaire-agent project):
  1. control set: NIS2, DORA and SOC 2 mappings turned around into one row per
     ISO/IEC 27001:2022 Annex A control ("gather once, comply many");
  2. knowledge base: one document per control with its name, the customer wording
     for what it covers, and the workspace's status, evidence, owner and review date;
  3. retrieval: local embeddings (no data leaves the machine) in a ChromaDB store
     kept inside the workspace;
  4. answers: drafted from recorded evidence only, with flags for a human reviewer.
"""
import csv
import os
import re
import shutil
from collections import defaultdict

from .workspace import KNOWLEDGE
from . import safecells

MODEL = os.environ.get("KB_MODEL", "BAAI/bge-base-en-v1.5")
# English-only model above; French questions use a multilingual one: bge-m3 served by the local Ollama,
# or the sentence-transformers model below when Ollama is off or bge-m3 is not pulled.
MODEL_FR = os.environ.get("KB_MODEL_FR", "ollama:bge-m3")
MODEL_FR_FALLBACK = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
OLLAMA = "http://127.0.0.1:11434"  # this machine only
FRAMEWORKS = {"nis2_to_iso27001.csv": ("NIS2", "nis2_ref"),
              "dora_to_iso27001.csv": ("DORA", "dora_ref"),
              "soc2_to_iso27001.csv": ("SOC 2", "tsc_ref")}
VERDICT = {"Implemented": "Yes", "In progress": "Partially", "Missing": "Not yet", "Not applicable": "Not applicable"}
CLOSE_CALL = 0.02
# Below this similarity the client has no evidence for the question, and the tool says so instead of answering.
# One limit per model, set on the tuning half of tests/trust/ only (see tests/trust/README.md).
MIN_SCORE = {"BAAI/bge-base-en-v1.5": 0.65, "ollama:bge-m3": 0.535, "sentence-transformers/paraphrase-multilingual-mpnet-base-v2": 0.56}
ASKS_FOR_NUMBER = re.compile(r"\b(how often|how long|how quickly|how fast|how many|within what time|for how long|what (?:share|percentage)"
                             r"|combien|à quelle fréquence|(?:sous|dans) quel délai|quel pourcentage|quand)\b", re.I)
HAS_NUMBER = re.compile(r"\d|\b(daily|weekly|monthly|quarterly|yearly|annual|every)\b", re.I)


class _OllamaModel:
    """Embeddings from the local Ollama, with the same encode() as sentence-transformers."""

    def __init__(self, name):
        self.name = name

    def encode(self, texts):
        import json
        import urllib.request
        import numpy as np
        req = urllib.request.Request(f"{OLLAMA}/api/embed", method="POST", headers={"Content-Type": "application/json"},
                                     data=json.dumps({"model": self.name, "input": list(texts)}).encode())
        with urllib.request.urlopen(req, timeout=600) as r:
            return np.array(json.loads(r.read())["embeddings"])


def french_model():
    """MODEL_FR, or the fallback when it needs an Ollama model that is not available."""
    if not MODEL_FR.startswith("ollama:"):
        return MODEL_FR
    import json
    import urllib.request
    try:
        with urllib.request.urlopen(f"{OLLAMA}/api/tags", timeout=5) as r:
            names = [m["name"] for m in json.loads(r.read())["models"]]
    except (OSError, ValueError, KeyError):
        return MODEL_FR_FALLBACK
    want = MODEL_FR.removeprefix("ollama:")
    return MODEL_FR if want in names or f"{want}:latest" in names else MODEL_FR_FALLBACK


def _store(ws, model_name):
    return ws.dir / "chroma_db" / model_name.replace("/", "__").replace(":", "__")


def _read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _refs(cell):
    return [r.strip() for r in (cell or "").split(";") if r.strip() and r.strip() != "-"]


def control_set():
    """Annex A control -> requirements it serves in each framework."""
    controls = defaultdict(lambda: defaultdict(list))
    for file_name, (fw, col) in FRAMEWORKS.items():
        for row in _read(KNOWLEDGE / file_name):
            for ctl in _refs(row["iso27001_annex_a"]):
                controls[ctl][fw].append(row[col])
    return controls


def documents(ws):
    """One knowledge-base document per control, with the workspace's evidence."""
    titles = {r["annex_a_control"]: r["title"] for r in _read(KNOWLEDGE / "annex_a_titles.csv")}
    topics = {r["annex_a_control"]: r["customers_ask_about"] for r in _read(KNOWLEDGE / "customer_topics.csv")}
    from .register import control_evidence
    evidence = control_evidence(ws)  # gap analysis first, then evidence.csv
    docs = {}
    for ctl, fws in control_set().items():
        e = evidence.get(ctl, {})
        also = "; ".join(f"{fw}: {'; '.join(refs)}" for fw, refs in fws.items())
        docs[ctl] = "\n".join([
            f"Company: {ws.label}",
            f"Control: ISO/IEC 27001:2022 {ctl} {titles.get(ctl, '')}",
            f"Customers ask about: {topics.get(ctl, titles.get(ctl, ''))}",
            f"Status: {e.get('status') or 'No evidence yet'}",
            f"Evidence: {e.get('evidence') or 'none recorded'}",
            f"Owner: {e.get('owner') or 'not assigned'}",
            f"Last reviewed: {e.get('last_reviewed') or 'never'}",
            f"Also answers: {also}",
        ])
    return docs


def index_text(doc):
    """What is compared with the question: control, topics and evidence. Owner, dates and framework references
    are left out because they make every document look alike."""
    d = _parse(doc)
    title = d.get("Control", "").replace("ISO/IEC 27001:2022 ", "").partition(" ")[2]
    return f"{title}. {d.get('Customers ask about', '')}. {d.get('Evidence', '')}"


def _collection(ws, rebuild, model_name=MODEL):
    import chromadb
    from chromadb.config import Settings

    db = _store(ws, model_name)
    if rebuild and db.exists():
        shutil.rmtree(db)
    if model_name.startswith("ollama:"):
        model = _OllamaModel(model_name.removeprefix("ollama:"))
    else:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer(model_name)
    client = chromadb.PersistentClient(path=str(db), settings=Settings(anonymized_telemetry=False))
    col = client.get_or_create_collection("controls", metadata={"hnsw:space": "cosine"})
    return model, col


def _index(ws, model, col):
    docs = documents(ws)
    ids = list(docs)
    texts = [docs[i] for i in ids]
    col.add(ids=ids, documents=texts, embeddings=model.encode([index_text(t) for t in texts]).tolist())
    return ids


def build(ws, model_name=MODEL):
    model, col = _collection(ws, rebuild=True, model_name=model_name)
    ids = _index(ws, model, col)
    return f"Knowledge base for {ws.label}: {len(ids)} controls indexed with {model_name}."


def _parse(text):
    return dict(line.partition(": ")[::2] for line in text.splitlines())


def _draft(question, hits, limit=None):
    """One draft answer. limit = lowest similarity that counts as evidence (None = not measured for this model)."""
    (best_text, best_score), runner = hits[0], hits[1] if len(hits) > 1 else None
    best = _parse(best_text)
    status = best.get("Status", "")
    control = best.get("Control", "").replace("ISO/IEC 27001:2022 ", "")
    if limit is not None and best_score < limit:
        return {"verdict": "No evidence", "answer": f"No evidence. Nothing recorded for this client answers the question. Closest control: {control}.",
                "control": control, "score": f"{best_score:.2f}", "needs_review": "yes",
                "review_reason": "no evidence recorded: ask the client, do not answer from the closest control"}
    flags = [] if limit is not None else ["no evidence limit measured for this embedding model: check every answer"]
    if status != "Implemented":
        flags.append(f"control is {status.lower()}: confirm wording with the owner")
    if ASKS_FOR_NUMBER.search(question) and not HAS_NUMBER.search(best.get("Evidence", "")):
        flags.append("question asks for a time or frequency; the evidence gives none")
    if runner and best_score - runner[1] < CLOSE_CALL:
        flags.append("close call with " + _parse(runner[0]).get("Control", "").replace("ISO/IEC 27001:2022 ", ""))
    verdict = VERDICT.get(status, "Unknown")
    answer = (f"{verdict}. {best.get('Evidence', '')}. Control: {control}. "
              f"Owner: {best.get('Owner', '')}; last reviewed {best.get('Last reviewed', 'never')}.")
    return {"verdict": verdict, "answer": answer, "control": control, "score": f"{best_score:.2f}",
            "needs_review": "yes" if flags else "no", "review_reason": "; ".join(flags)}


def ready_collection(ws, model_name=MODEL):
    import hashlib
    model, col = _collection(ws, rebuild=False, model_name=model_name)
    stamp = _store(ws, model_name) / "docs_hash.txt"
    digest = hashlib.sha256(repr(sorted((k, v, index_text(v)) for k, v in documents(ws).items())).encode()).hexdigest()
    if col.count() == 0 or not stamp.exists() or stamp.read_text() != digest:
        if col.count():
            col.delete(ids=col.get()["ids"])  # evidence changed: re-index in place (Windows cannot delete an open store)
        _index(ws, model, col)
        stamp.write_text(digest)
    return model, col


def draft_all(ws, questions, model_name=MODEL):
    """Draft one answer per question text, using the given embedding model."""
    model, col = ready_collection(ws, model_name)
    res = col.query(query_embeddings=model.encode(questions).tolist(), n_results=2)
    return [_draft(q, [(d, 1 - dist) for d, dist in zip(docs, dists)], MIN_SCORE.get(model_name))
            for q, docs, dists in zip(questions, res["documents"], res["distances"])]


def answer(ws, questionnaire_name):
    path = ws.dir / "questionnaires" / questionnaire_name
    if not path.exists():
        raise SystemExit(f"No questionnaire {questionnaire_name} in workspace '{ws.slug}'.")
    questions = _read(path)
    drafts = draft_all(ws, [q["question"] for q in questions])
    rows = [{"id": q["id"], "question": q["question"], **d} for q, d in zip(questions, drafts)]

    stem = path.stem.replace("questionnaire", "answers")
    with open(ws.output / f"{stem}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = safecells.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    flagged = sum(r["needs_review"] == "yes" for r in rows)
    md = [f"# {ws.label}: draft answers to {path.name}", "",
          f"{len(rows)} questions; {len(rows) - flagged} ready, {flagged} flagged for human review.", "",
          "| ID | Question | Draft answer | Control | Review |", "|---|---|---|---|---|"]
    md += [f"| {r['id']} | {r['question']} | {r['answer']} | {r['control']} | "
           f"{r['review_reason'] if r['needs_review'] == 'yes' else 'ready'} |" for r in rows]
    (ws.output / f"{stem}.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    summary = f"{len(rows)} answers drafted: {len(rows) - flagged} ready, {flagged} flagged -> output/{stem}.md"
    if "expected_control" in questions[0]:
        right = sum(r["control"].split(" ")[0] in q["expected_control"].split("|") for q, r in zip(questions, rows))
        summary += f"\nScore: {right}/{len(rows)} correct controls."
    return summary


def ask(ws, question, k=3):
    """Free question: show the closest controls and their evidence."""
    model, col = ready_collection(ws)
    res = col.query(query_embeddings=model.encode([question]).tolist(), n_results=k)
    out = []
    for i, (doc, dist) in enumerate(zip(res["documents"][0], res["distances"][0]), 1):
        d = _parse(doc)
        out.append(f"{i}. {d.get('Control', '').replace('ISO/IEC 27001:2022 ', '')} "
                   f"[{d.get('Status')}] (score {1 - dist:.2f})\n   {d.get('Evidence')}")
    return "\n".join(out)
