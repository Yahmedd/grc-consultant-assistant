"""The engagement in order: which step is done, which comes next, and the exact command to run.

Same order as a consultancy engagement: scoping, assessment, AI and suppliers when they apply,
customer questionnaires, the client report, then a review every few months.
"""
import csv
import json

STEPS = [
    # id, title EN, title FR, what it gives EN, what it gives FR, command
    ("intake", "Scope the client", "Cadrer le client",
     "Which laws, contracts and standards apply, and who the regulators are",
     "Les lois, contrats et normes qui s'appliquent, et les autorités concernées", "intake {s} init  ->  intake {s}"),
    ("proposal", "Send the proposal", "Envoyer la proposition",
     "Phases, days, timeline and price range for the client", "Phases, jours, planning et budget pour le client", "proposal {s}"),
    ("evidence", "Request documents", "Demander les documents",
     "The list of documents to collect, sent as Excel and tracked", "La liste des documents à collecter, envoyée en Excel et suivie",
     "evidence {s}"),
    ("gap", "Assess ISO 27001", "Évaluer l'ISO 27001",
     "Status of every requirement, dated action plan, draft Statement of Applicability",
     "Statut de chaque exigence, plan d'action daté, projet de déclaration d'applicabilité", "gap {s} init  ->  gap {s}"),
    ("ai", "Screen AI systems", "Analyser les systèmes d'IA",
     "AI Act category per system and ISO 42001 gaps", "Catégorie AI Act par système et écarts ISO 42001", "ai {s} init  ->  ai {s}"),
    ("supplier", "Assess key suppliers", "Évaluer les fournisseurs clés",
     "Supplier tiers, risk register, heat map", "Niveaux fournisseurs, registre des risques, cartographie", "supplier {s}"),
    ("policy", "Draft the policies", "Rédiger les politiques",
     "Policies written from the client's profile, ready for review", "Politiques rédigées à partir du profil client, prêtes à relire", "policy {s} all"),
    ("isms", "Build the ISMS", "Construire le SMSI",
     "Scope, risk register, objectives, training, audit programme, management review",
     "Périmètre, registre des risques, objectifs, formation, programme d'audit, revue de direction", "isms {s}"),
    ("ebios", "Run the EBIOS RM analysis", "Mener l'analyse EBIOS RM",
     "The five workshops of the French risk method, drafted from the files above", "Les cinq ateliers de la méthode EBIOS RM, préparés à partir des fichiers ci-dessus",
     "ebios {s}"),
    ("questionnaires", "Answer customer questionnaires", "Répondre aux questionnaires clients",
     "Draft answers grounded in the client's evidence", "Réponses fondées sur les preuves du client", "kb {s}  ->  answer / fill {s} <file>"),
    ("dashboard", "Build the client dashboard", "Produire le tableau de bord client",
     "One page for management, in English or French", "Une page pour la direction, en anglais ou en français", "dashboard {s}"),
    ("review", "Review progress", "Suivre les progrès",
     "Re-run the dashboard after each review to track progress over time", "Relancer le tableau de bord à chaque revue pour suivre les progrès", "dashboard {s}  (each review)"),
]


def _profile(ws):
    p = ws.dir / "profile.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def status(ws):
    prof = _profile(ws)
    keys = {x["key"] for x in prof["applies"]} if prof else set()
    ans = prof["answers"] if prof else {}
    hist = ws.dir / "history.csv"
    reviews = len(list(csv.DictReader(open(hist, encoding="utf-8")))) if hist.exists() else 0
    has_iso = (ws.dir / "gap.csv").exists() or ((ws.dir / "evidence.csv").exists()
                                                 and len((ws.dir / "evidence.csv").read_text(encoding="utf-8").splitlines()) > 1)
    done = {
        "intake": prof is not None,
        "proposal": any(ws.output.glob("proposal*.md")),
        "policy": any((ws.output / "policies").glob("*.md")) if (ws.output / "policies").exists() else False,
        "evidence": any(ws.output.glob("evidence_request*.xlsx")),
        "isms": (ws.output / "isms").exists() and any((ws.output / "isms").glob("isms_registers*.xlsx")),
        "ebios": any((ws.output / "ebios").glob("05_risk_treatment*.md")) if (ws.output / "ebios").exists() else False,
        "gap": has_iso,
        "ai": (ws.dir / "ai_systems.csv").exists(),
        "supplier": (ws.dir / "suppliers" / "suppliers.csv").exists(),
        "questionnaires": any(ws.output.glob("*_answers.csv")) or any(ws.output.glob("*_filled.xlsx")),
        "dashboard": (ws.output / "dashboard.html").exists() or (ws.output / "dashboard_fr.html").exists(),
        "review": reviews >= 2,
    }
    skip = {
        # a French method: proposed to clients in France, kept for anyone who already ran it
        "ebios": prof is not None and ans.get("country") != "fr" and not done["ebios"],
        "ai": prof is not None and "aiact" not in keys and not done["ai"],
        "supplier": prof is not None and not ans.get("key_suppliers") and not done["supplier"],
    }
    out = []
    for sid, ten, tfr, gen, gfr, cmd in STEPS:
        st = "done" if done[sid] else "skip" if skip.get(sid) else "todo"
        out.append({"id": sid, "title": {"en": ten, "fr": tfr}, "gives": {"en": gen, "fr": gfr},
                    "command": "assistant.py " + cmd.format(s=ws.slug).replace("->  ", "->  assistant.py "), "state": st})
    # a step left behind while later steps are done is "open" (amber), not "next" in the middle of ticks
    last_done = max((i for i, x in enumerate(out) if x["state"] == "done"), default=-1)
    for i, x in enumerate(out):
        if x["state"] == "todo" and i < last_done:
            x["state"] = "open"
    nxt = next((x for x in out if x["state"] in ("open", "todo")), None)
    if nxt:
        nxt["next"] = True
        if nxt["state"] == "todo":
            nxt["state"] = "next"
    return out


def show(ws, lang="en"):
    mark = {"done": "[x]", "next": "[>]", "open": "[!]", "todo": "[ ]", "skip": "[-]"}
    word = {"en": {"skip": "does not apply"}, "fr": {"skip": "ne s'applique pas"}}[lang]
    lines = [f"{ws.label}", ""]
    for i, s in enumerate(status(ws), 1):
        tail = f"  ({word['skip']})" if s["state"] == "skip" else ""
        lines.append(f" {mark[s['state']]} {i}. {s['title'][lang]}{tail}")
        if s.get("next"):
            lines += [f"       {s['gives'][lang]}", f"       run: {s['command']}"]
    lines += _where(ws, lang)
    if not any(s.get("next") for s in status(ws)):
        lines += ["", "All steps done. Re-run the dashboard after each review." if lang == "en"
                  else "Toutes les étapes sont faites. Relancez le tableau de bord à chaque revue."]
    return "\n".join(lines)


def _where(ws, lang):
    """'Where are we?': what is done, what is blocked and who can unblock it, the 3 most useful next actions."""
    import json
    from datetime import date
    from . import register
    fr = lang == "fr"
    out = ["", "Où en est-on ?" if fr else "Where are we?"]
    steps = status(ws)
    done = sum(x["state"] == "done" for x in steps)
    todo = [x for x in steps if x["state"] != "skip"]
    out.append(("  Fait : " if fr else "  Done: ") + f"{done}/{len(todo)} " + ("étapes" if fr else "steps"))
    blocked = []
    pp = ws.dir / "profile.json"
    if pp.exists():
        from .intake import QUESTIONS
        qtext = {q[0]: q[3] if fr else q[2] for q in QUESTIONS}
        for q in json.loads(pp.read_text(encoding="utf-8")).get("open_questions", []):
            q = qtext.get(q, q)
            blocked.append((f"question de cadrage sans réponse : {q}" if fr else f"scoping question unanswered: {q}", "client"))
    try:
        acts = register.build(ws, date.today(), lang)["actions"]
    except Exception:
        acts = []
    today = date.today().isoformat()
    late = [a for a in acts if a["due"] < today]
    noown = [a for a in acts if a["priority"] == "P1" and not a["owner"]]
    if late:
        blocked.append((f"{len(late)} action(s) en retard" if fr else f"{len(late)} action(s) overdue", "owners" if not fr else "responsables"))
    if noown:
        blocked.append((f"{len(noown)} action(s) P1 sans responsable" if fr else f"{len(noown)} P1 action(s) with no owner",
                        "direction" if fr else "management"))
    out.append(("  Bloque : " if fr else "  Blocked: ") + ("rien" if fr and not blocked else "nothing" if not blocked else ""))
    out += [f"    - {b}  ->  {'à débloquer par' if fr else 'unblocked by'} {w}" for b, w in blocked]
    nxt = sorted(acts, key=lambda a: (a["priority"], a["due"]))[:3]
    if nxt:
        out.append("  3 prochaines actions :" if fr else "  Next 3 actions:")
        out += [f"    {a['priority']} {a['framework']} {a['id']} · {a['action']} · {a['owner'] or ('à attribuer' if fr else 'to assign')} · {a['due']}" for a in nxt]
    return out
