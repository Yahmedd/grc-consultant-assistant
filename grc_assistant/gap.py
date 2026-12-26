"""ISO/IEC 27001:2022 gap analysis for one client workspace, in English or French.

My method, in three steps:
  1. `gap <slug> init` writes gap.csv (clauses 4-10 and the 93 Annex A controls,
     all "not started") and an interview sheet with one question per line;
  2. after the interviews, the consultant sets one status per line in gap.csv,
     with the evidence seen, the owner and notes;
  3. `gap <slug>` scores everything and writes the report, a dated action plan
     and a draft Statement of Applicability.

Statuses, from least to most mature, with the score each one is worth:
  not started 0, in progress 25, documented 50, implemented 75, evidenced 100.
French statuses are accepted too (non commencé, en cours, documenté, mis en œuvre, prouvé).
"n/a" lines leave the score but need a justification (it goes into the SoA).

Language: `--fr` or `--en` on the command line, otherwise "language" in
workspace.json, otherwise English.
"""
import csv
from collections import Counter, defaultdict
from datetime import date, timedelta

from .workspace import KNOWLEDGE
from . import safecells

SCORE = {"not started": 0, "in progress": 25, "documented": 50, "implemented": 75, "evidenced": 100}
STATUSES = list(SCORE) + ["n/a"]
FROM_FR = {"non commencé": "not started", "en cours": "in progress", "documenté": "documented",
           "mis en œuvre": "implemented", "mis en oeuvre": "implemented", "prouvé": "evidenced",
           "non applicable": "n/a"}
FIELDS = ["id", "requirement", "status", "evidence", "owner", "notes", "justification"]
DAYS = {"P1": 30, "P2": 60, "P3": 90, "P4": 90}

TEXT = {
    "en": {
        "status": {s: s for s in STATUSES},
        "theme": {},
        "action": {
            "not started": "Decide how to cover it, write the rule or procedure and name an owner",
            "in progress": "Finish the work and get it approved",
            "documented": "Put it in place and start keeping records",
            "implemented": "Collect proof an auditor will accept (records, logs, screenshots)",
            "n/a": "Write why this control does not apply (needed in the SoA)",
        },
        "to_assign": "to assign",
        "selected": "Selected to treat identified risks",
        "yes": "yes", "no": "no",
        "interview_title": "ISO 27001 interview sheet",
        "interview_intro": ["One question per requirement. Note the answer and the proof shown, then set the status in gap.csv:",
                            "not started / in progress / documented / implemented / evidenced / n/a (with a reason)."],
        "doc_required": "document required",
        "title": "ISO/IEC 27001:2022 gap analysis",
        "report_date": "Report date: {d}. Method and scale: see the end of this report.",
        "summary": "Summary",
        "overall": "**Overall maturity: {p} %** over {n} applicable requirements ({na} marked not applicable).",
        "docs": "**Required documents: {ok} of {n}** are at least written.",
        "actions": "**Actions: {n}** ({p1} P1, {p2} P2, {p3} P3, {p4} P4).",
        "clause_note": "Certification needs every clause 4-10 in place, so all clause gaps are P1.",
        "by_theme": "Maturity by theme",
        "theme_head": "| Theme | Requirements | Maturity | Not started | In progress | Documented | Implemented | Evidenced | N/A |",
        "docs_title": "Required documents (clauses 4-10)",
        "docs_head": "| Clause | Document | Status | Evidence seen |",
        "prio": {"P1": "P1: needed for certification (30 days)", "P2": "P2: controls not started (60 days)",
                 "P3": "P3: finish and put in place (90 days)", "P4": "P4: collect proof (90 days)"},
        "act_head": "| Ref | Requirement | Now | Action | Owner | Target |",
        "method_title": "Method",
        "method": ("Each requirement was discussed with the people who own it, and the proof they showed was noted. Scale: "
                   "not started 0, in progress 25, documented 50, implemented 75, evidenced 100 (proof an auditor would accept). "
                   "Maturity is the average over applicable requirements. Control names are short descriptions, not the official "
                   "ISO titles. This is a readiness assessment, not a certification audit."),
        "files": "Files: `gap_action_plan.csv` (open in Excel), `soa_draft.csv` (draft Statement of Applicability).",
        "plan_cols": ["priority", "id", "requirement", "status", "action", "document_required", "owner", "target_date", "notes"],
        "soa_cols": ["control", "description", "applicable", "justification", "status", "evidence"],
    },
    "fr": {
        "status": {"not started": "non commencé", "in progress": "en cours", "documented": "documenté",
                   "implemented": "mis en œuvre", "evidenced": "prouvé", "n/a": "non applicable"},
        "theme": {"Clauses 4-10": "Clauses 4 à 10", "A.5 Organisational": "A.5 Organisationnel",
                  "A.6 People": "A.6 Personnes", "A.7 Physical": "A.7 Physique", "A.8 Technological": "A.8 Technologique"},
        "action": {
            "not started": "Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable",
            "in progress": "Terminer le travail et le faire approuver",
            "documented": "Le mettre en place et commencer à garder des traces",
            "implemented": "Rassembler des preuves acceptables par un auditeur (enregistrements, journaux, captures)",
            "n/a": "Écrire pourquoi cette mesure ne s'applique pas (nécessaire dans la DdA)",
        },
        "to_assign": "à désigner",
        "selected": "Retenue pour traiter les risques identifiés",
        "yes": "oui", "no": "non",
        "interview_title": "Grille d'entretien ISO 27001",
        "interview_intro": ["Une question par exigence. Noter la réponse et la preuve montrée, puis renseigner le statut dans gap.csv :",
                            "non commencé / en cours / documenté / mis en œuvre / prouvé / non applicable (avec une justification)."],
        "doc_required": "document exigé",
        "title": "Analyse d'écarts ISO/IEC 27001:2022",
        "report_date": "Date du rapport : {d}. Méthode et échelle : voir la fin du rapport.",
        "summary": "Synthèse",
        "overall": "**Maturité globale : {p} %** sur {n} exigences applicables ({na} jugées non applicables).",
        "docs": "**Documents exigés : {ok} sur {n}** sont au moins rédigés.",
        "actions": "**Actions : {n}** ({p1} P1, {p2} P2, {p3} P3, {p4} P4).",
        "clause_note": "La certification exige toutes les clauses 4 à 10 : chaque écart sur une clause est donc P1.",
        "by_theme": "Maturité par thème",
        "theme_head": "| Thème | Exigences | Maturité | Non commencé | En cours | Documenté | Mis en œuvre | Prouvé | Non applicable |",
        "docs_title": "Documents exigés (clauses 4 à 10)",
        "docs_head": "| Clause | Document | Statut | Preuve vue |",
        "prio": {"P1": "P1 : nécessaire à la certification (30 jours)", "P2": "P2 : mesures non commencées (60 jours)",
                 "P3": "P3 : terminer et mettre en place (90 jours)", "P4": "P4 : rassembler les preuves (90 jours)"},
        "act_head": "| Réf. | Exigence | Aujourd'hui | Action | Responsable | Échéance |",
        "method_title": "Méthode",
        "method": ("Chaque exigence a été discutée avec ses responsables, et les preuves montrées ont été notées. Échelle : "
                   "non commencé 0, en cours 25, documenté 50, mis en œuvre 75, prouvé 100 (preuve acceptable par un auditeur). "
                   "La maturité est la moyenne sur les exigences applicables. Les intitulés des mesures sont des descriptions "
                   "courtes, pas les titres officiels de la norme. Il s'agit d'une évaluation de préparation, pas d'un audit de certification."),
        "files": "Fichiers : `gap_action_plan_fr.csv` (s'ouvre dans Excel), `soa_draft_fr.csv` (projet de déclaration d'applicabilité).",
        "plan_cols": ["priorite", "ref", "exigence", "statut", "action", "document_exige", "responsable", "echeance", "notes"],
        "soa_cols": ["mesure", "description", "applicable", "justification", "statut", "preuve"],
    },
}


def _read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def requirements():
    return _read(KNOWLEDGE / "iso27001_requirements.csv")


def _lang(ws, lang):
    lang = lang or ws.meta.get("language", "en")
    if lang not in TEXT:
        raise SystemExit(f"Unknown language '{lang}' (use en or fr).")
    return lang


def _field(req, name, lang):
    return req.get(f"{name}_fr") if lang == "fr" and req.get(f"{name}_fr") else req[name]


def init(ws, lang=None):
    lang = _lang(ws, lang)
    t = TEXT[lang]
    path = ws.dir / "gap.csv"
    if path.exists():
        raise SystemExit(f"{path} already exists; edit it or delete it first.")
    reqs = requirements()
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = safecells.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows({"id": r["id"], "requirement": _field(r, "requirement", lang),
                     "status": t["status"]["not started"]} for r in reqs)
    md = [f"# {_label(ws, lang)} : {t['interview_title']}" if lang == "fr" else f"# {ws.label}: {t['interview_title']}", "",
          *t["interview_intro"], ""]
    theme = None
    for r in reqs:
        if r["theme"] != theme:
            theme = r["theme"]
            md += ["", f"## {t['theme'].get(theme, theme)}", ""]
        doc = _field(r, "mandatory_document", lang)
        doc = f" *({t['doc_required']} : {doc})*" if lang == "fr" and doc else (f" *({t['doc_required']}: {doc})*" if doc else "")
        md.append(f"- **{r['id']}** {_field(r, 'interview_question', lang)}{doc}")
    (ws.output / f"gap_interview{_sfx(lang)}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return f"Created gap.csv ({len(reqs)} requirements) and output/gap_interview{_sfx(lang)}.md."


def _priority(req, row):
    status = row["status"]
    if status == "n/a":
        return "P1" if not row.get("justification", "").strip() else None
    if status == "evidenced":
        return None
    if req["type"] == "clause":
        return "P1"  # certification needs every clause in place
    return {"not started": "P2", "in progress": "P3", "documented": "P3", "implemented": "P4"}[status]


def _pct(rows):
    scored = [SCORE[r["status"]] for r in rows if r["status"] != "n/a"]
    return round(sum(scored) / len(scored), 1) if scored else 0.0


def _sfx(lang):
    return "_fr" if lang == "fr" else ""


def _label(ws, lang):
    return ws.label.replace(" (fictional)", " (fictif)") if lang == "fr" else ws.label


def _csv(f, lang):
    return safecells.writer(f, delimiter=";" if lang == "fr" else ",")  # French Excel expects semicolons


def _num(x, lang):
    return str(x).replace(".", ",") if lang == "fr" else str(x)


def analyse(ws, start=None, lang=None):
    lang = _lang(ws, lang)
    t = TEXT[lang]
    path = ws.dir / "gap.csv"
    if not path.exists():
        raise SystemExit(f"No gap.csv yet. Run: assistant.py gap {ws.slug} init")
    start = date.fromisoformat(start) if start else date.today()
    reqs = {r["id"]: r for r in requirements()}
    rows = _read(path)
    for r in rows:
        s = r["status"].strip().lower()
        r["status"] = FROM_FR.get(s, s)
    bad = [f"{r['id']}: '{r['status']}'" for r in rows if r["status"] not in STATUSES]
    if bad:
        raise SystemExit("Unknown status (use " + ", ".join(STATUSES) + " or the French words):\n  " + "\n  ".join(bad))
    missing = [i for i in reqs if i not in {r["id"] for r in rows}]
    if missing:
        raise SystemExit("gap.csv is missing: " + ", ".join(missing))

    by_theme = defaultdict(list)
    for r in rows:
        by_theme[reqs[r["id"]]["theme"]].append(r)
    st = t["status"]

    actions = []
    for r in rows:
        p = _priority(reqs[r["id"]], r)
        if not p:
            continue
        req = reqs[r["id"]]
        actions.append({"priority": p, "id": r["id"], "requirement": _field(req, "requirement", lang),
                        "status": st[r["status"]], "action": t["action"][r["status"]],
                        "document_required": _field(req, "mandatory_document", lang),
                        "owner": r.get("owner") or t["to_assign"],
                        "target_date": (start + timedelta(days=DAYS[p])).isoformat(),
                        "notes": r.get("notes", "")})
    order = list(reqs)
    actions.sort(key=lambda a: (a["priority"], order.index(a["id"])))
    with open(ws.output / f"gap_action_plan{_sfx(lang)}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = _csv(f, lang)
        w.writerow(t["plan_cols"])
        w.writerows(list(a.values()) for a in actions)

    with open(ws.output / f"soa_draft{_sfx(lang)}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = _csv(f, lang)
        w.writerow(t["soa_cols"])
        for r in rows:
            req = reqs[r["id"]]
            if req["type"] != "control":
                continue
            na = r["status"] == "n/a"
            w.writerow([r["id"], _field(req, "requirement", lang), t["no"] if na else t["yes"],
                        r.get("justification", "") if na else t["selected"], st[r["status"]], r.get("evidence", "")])

    overall = _pct(rows)
    counts = Counter(r["status"] for r in rows)
    pc = Counter(a["priority"] for a in actions)
    docs = [r for r in rows if reqs[r["id"]]["type"] == "clause" and reqs[r["id"]]["mandatory_document"]]
    docs_ok = sum(SCORE.get(r["status"], 0) >= 50 for r in docs)
    sep = " : " if lang == "fr" else ": "

    md = [f"# {_label(ws, lang)}{sep}{t['title']}", "", t["report_date"].format(d=start.isoformat()), "",
          f"## {t['summary']}", "",
          "- " + t["overall"].format(p=_num(overall, lang), n=sum(c for s, c in counts.items() if s != "n/a"),
                                     na=counts.get("n/a", 0)),
          "- " + t["docs"].format(ok=docs_ok, n=len(docs)),
          "- " + t["actions"].format(n=len(actions), p1=pc.get("P1", 0), p2=pc.get("P2", 0),
                                     p3=pc.get("P3", 0), p4=pc.get("P4", 0)),
          "- " + t["clause_note"], "",
          f"## {t['by_theme']}", "", t["theme_head"], "|---|---|---|---|---|---|---|---|---|"]
    for theme, trs in by_theme.items():
        c = Counter(r["status"] for r in trs)
        md.append(f"| {t['theme'].get(theme, theme)} | {len(trs)} | {_num(_pct(trs), lang)} % | "
                  + " | ".join(str(c.get(s, 0)) for s in STATUSES) + " |")
    md += ["", f"## {t['docs_title']}", "", t["docs_head"], "|---|---|---|---|"]
    md += [f"| {r['id']} | {_field(reqs[r['id']], 'mandatory_document', lang)} | {st[r['status']]} | {r.get('evidence') or '-'} |"
           for r in docs]
    for p in ("P1", "P2", "P3", "P4"):
        items = [a for a in actions if a["priority"] == p]
        if items:
            md += ["", f"## {t['prio'][p]}", "", t["act_head"], "|---|---|---|---|---|---|"]
            md += [f"| {a['id']} | {a['requirement']} | {a['status']} | {a['action']} | {a['owner']} | {a['target_date']} |"
                   for a in items]
    md += ["", f"## {t['method_title']}", "", t["method"], "", t["files"]]
    (ws.output / f"gap_report{_sfx(lang)}.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    return (f"{ws.label}: maturity {overall} %, {len(actions)} actions "
            f"({pc.get('P1', 0)} P1, {pc.get('P2', 0)} P2, {pc.get('P3', 0)} P3, {pc.get('P4', 0)} P4); "
            f"required documents {docs_ok}/{len(docs)}; language {lang}.\n"
            f"Wrote output/gap_report{_sfx(lang)}.md, gap_action_plan{_sfx(lang)}.csv, soa_draft{_sfx(lang)}.csv.")
