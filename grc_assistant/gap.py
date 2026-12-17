"""ISO/IEC 27001:2022 gap analysis for one client workspace.

My method, in three steps:
  1. `gap <slug> init` writes gap.csv (clauses 4-10 and the 93 Annex A controls,
     all "not started") and an interview sheet with one question per line;
  2. after the interviews, the consultant sets one status per line in gap.csv,
     with the evidence seen, the owner and notes;
  3. `gap <slug>` scores everything and writes the report, a dated action plan
     and a draft Statement of Applicability.

Statuses, from least to most mature, with the score each one is worth:
  not started 0, in progress 25, documented 50, implemented 75, evidenced 100.
"n/a" lines leave the score but need a justification (it goes into the SoA).
"implemented" means it is done; "evidenced" means I have seen proof an auditor
would accept (record, log, screenshot, signed document).
"""
import csv
from collections import Counter, defaultdict
from datetime import date, timedelta

from .workspace import KNOWLEDGE

SCORE = {"not started": 0, "in progress": 25, "documented": 50, "implemented": 75, "evidenced": 100}
STATUSES = list(SCORE) + ["n/a"]
FIELDS = ["id", "requirement", "status", "evidence", "owner", "notes", "justification"]
ACTION = {
    "not started": "Decide how to cover it, write the rule or procedure and name an owner",
    "in progress": "Finish the work and get it approved",
    "documented": "Put it in place and start keeping records",
    "implemented": "Collect proof an auditor will accept (records, logs, screenshots)",
}
DAYS = {"P1": 30, "P2": 60, "P3": 90, "P4": 90}


def _read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def requirements():
    return _read(KNOWLEDGE / "iso27001_requirements.csv")


def init(ws):
    path = ws.dir / "gap.csv"
    if path.exists():
        raise SystemExit(f"{path} already exists; edit it or delete it first.")
    reqs = requirements()
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows({"id": r["id"], "requirement": r["requirement"], "status": "not started"} for r in reqs)
    md = [f"# {ws.label}: ISO 27001 interview sheet", "",
          "One question per requirement. Note the answer and the proof shown, then set the status in gap.csv:",
          "not started / in progress / documented / implemented / evidenced / n/a (with a reason).", ""]
    theme = None
    for r in reqs:
        if r["theme"] != theme:
            theme = r["theme"]
            md += ["", f"## {theme}", ""]
        doc = f" *(document required: {r['mandatory_document']})*" if r["mandatory_document"] else ""
        md.append(f"- **{r['id']}** {r['interview_question']}{doc}")
    (ws.output / "gap_interview.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return f"Created gap.csv ({len(reqs)} requirements) and output/gap_interview.md."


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


def analyse(ws, start=None):
    path = ws.dir / "gap.csv"
    if not path.exists():
        raise SystemExit(f"No gap.csv yet. Run: assistant.py gap {ws.slug} init")
    start = date.fromisoformat(start) if start else date.today()
    reqs = {r["id"]: r for r in requirements()}
    rows = _read(path)
    bad = [f"{r['id']}: '{r['status']}'" for r in rows if r["status"].strip().lower() not in STATUSES]
    if bad:
        raise SystemExit("Unknown status (use " + ", ".join(STATUSES) + "):\n  " + "\n  ".join(bad))
    for r in rows:
        r["status"] = r["status"].strip().lower()
    missing = [i for i in reqs if i not in {r["id"] for r in rows}]
    if missing:
        raise SystemExit("gap.csv is missing: " + ", ".join(missing))

    by_theme = defaultdict(list)
    for r in rows:
        by_theme[reqs[r["id"]]["theme"]].append(r)

    actions = []
    for r in rows:
        p = _priority(reqs[r["id"]], r)
        if not p:
            continue
        what = ("Write why this control does not apply (needed in the SoA)" if r["status"] == "n/a"
                else ACTION[r["status"]])
        actions.append({"priority": p, "id": r["id"], "requirement": reqs[r["id"]]["requirement"],
                        "status": r["status"], "action": what,
                        "document_required": reqs[r["id"]]["mandatory_document"],
                        "owner": r.get("owner") or "to assign",
                        "target_date": (start + timedelta(days=DAYS[p])).isoformat(),
                        "notes": r.get("notes", "")})
    actions.sort(key=lambda a: (a["priority"], list(reqs).index(a["id"])))
    with open(ws.output / "gap_action_plan.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(actions[0]) if actions else ["priority"])
        w.writeheader()
        w.writerows(actions)

    with open(ws.output / "soa_draft.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["control", "description", "applicable", "justification", "status", "evidence"])
        for r in rows:
            if reqs[r["id"]]["type"] != "control":
                continue
            na = r["status"] == "n/a"
            w.writerow([r["id"], reqs[r["id"]]["requirement"], "no" if na else "yes",
                        r.get("justification", "") if na else "Selected to treat identified risks",
                        r["status"], r.get("evidence", "")])

    overall = _pct(rows)
    counts = Counter(r["status"] for r in rows)
    pcount = Counter(a["priority"] for a in actions)
    clause_rows = [r for r in rows if reqs[r["id"]]["type"] == "clause"]
    docs = [r for r in clause_rows if reqs[r["id"]]["mandatory_document"]]
    docs_ok = sum(SCORE.get(r["status"], 0) >= 50 for r in docs)

    md = [f"# {ws.label}: ISO/IEC 27001:2022 gap analysis", "",
          f"Report date: {start.isoformat()}. Method and scale: see the end of this report.", "",
          "## Summary", "",
          f"- **Overall maturity: {overall} %** over {sum(c for s, c in counts.items() if s != 'n/a')} applicable requirements"
          f" ({counts.get('n/a', 0)} marked not applicable).",
          f"- **Required documents: {docs_ok} of {len(docs)}** are at least written.",
          f"- **Actions: {len(actions)}** ({pcount.get('P1', 0)} P1, {pcount.get('P2', 0)} P2, "
          f"{pcount.get('P3', 0)} P3, {pcount.get('P4', 0)} P4).",
          "- Certification needs every clause 4-10 in place, so all clause gaps are P1.", "",
          "## Maturity by theme", "",
          "| Theme | Requirements | Maturity | Not started | In progress | Documented | Implemented | Evidenced | N/A |",
          "|---|---|---|---|---|---|---|---|---|"]
    for theme, trs in by_theme.items():
        c = Counter(r["status"] for r in trs)
        md.append(f"| {theme} | {len(trs)} | {_pct(trs)} % | " + " | ".join(str(c.get(s, 0)) for s in STATUSES) + " |")
    md += ["", "## Required documents (clauses 4-10)", "", "| Clause | Document | Status | Evidence seen |", "|---|---|---|---|"]
    md += [f"| {r['id']} | {reqs[r['id']]['mandatory_document']} | {r['status']} | {r.get('evidence') or '-'} |" for r in docs]
    for p, title in (("P1", "P1: needed for certification (30 days)"), ("P2", "P2: controls not started (60 days)"),
                     ("P3", "P3: finish and put in place (90 days)"), ("P4", "P4: collect proof (90 days)")):
        items = [a for a in actions if a["priority"] == p]
        if not items:
            continue
        md += ["", f"## {title}", "", "| Ref | Requirement | Now | Action | Owner | Target |", "|---|---|---|---|---|---|"]
        md += [f"| {a['id']} | {a['requirement']} | {a['status']} | {a['action']} | {a['owner']} | {a['target_date']} |" for a in items]
    md += ["", "## Method", "",
           "Each requirement was discussed with the people who own it, and the proof they showed was noted. Scale: "
           "not started 0, in progress 25, documented 50, implemented 75, evidenced 100 (proof an auditor would accept). "
           "Maturity is the average over applicable requirements. Control names are short descriptions, not the official "
           "ISO titles. This is a readiness assessment, not a certification audit.",
           "", "Files: `gap_action_plan.csv` (open in Excel), `soa_draft.csv` (draft Statement of Applicability)."]
    (ws.output / "gap_report.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    return (f"{ws.label}: maturity {overall} %, {len(actions)} actions "
            f"({pcount.get('P1', 0)} P1, {pcount.get('P2', 0)} P2, {pcount.get('P3', 0)} P3, {pcount.get('P4', 0)} P4); "
            f"required documents {docs_ok}/{len(docs)}.\n"
            "Wrote output/gap_report.md, output/gap_action_plan.csv, output/soa_draft.csv.")
