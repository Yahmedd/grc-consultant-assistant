"""Fill a customer's own Excel security questionnaire, in place, on a copy.

The customer's file keeps its layout. For each sheet the assistant finds the
question column and the answer column from the headers, writes a draft answer
where the answer cell is empty, and adds three review columns at the end:
the ISO 27001 control used, the evidence status and what the consultant must
check. Answer cells are coloured: green = ready, yellow = check before sending.
The original file is never modified.
"""
import re
import shutil
from pathlib import Path

from . import questionnaire
from . import safecells

QUESTION_HEADER = re.compile(r"question|exigence|requirement|contr[oô]le|control|item|point", re.I)
ANSWER_HEADER = re.compile(r"r[ée]ponse|answer|response|reply", re.I)
ID_HEADER = re.compile(r"^(id|n°|no\.?|num|#|r[ée]f)", re.I)
FRENCH = re.compile(r"[éèêàùçô]|\b(vous|votre|vos|est-ce|avez|êtes|les|des|une|pour|sont|quelle|comment)\b", re.I)

VERDICT_FR = {"Yes": "Oui", "Partially": "Partiellement", "Not yet": "Pas encore", "Unknown": "À vérifier"}
NO_EVIDENCE_FR = "Aucune preuve enregistrée. Question à poser au client. Mesure la plus proche : "
GREEN, YELLOW = "C6EFCE", "FFEB9C"
EXTRA = ["Assistant: ISO 27001 control", "Assistant: evidence status", "Assistant: to check before sending"]


def _header(ws):
    """Return (header_row, question_col, answer_col or None) from the first 15 rows."""
    for row in ws.iter_rows(min_row=1, max_row=min(15, ws.max_row)):
        if sum(1 for c in row if str(c.value or "").strip()) < 2:
            continue  # a title or empty row, not a header
        q_col = a_col = None
        for cell in row:
            text = str(cell.value or "").strip()
            if not text or len(text) > 60:
                continue
            if a_col is None and ANSWER_HEADER.search(text):
                a_col = cell.column
            elif q_col is None and QUESTION_HEADER.search(text) and not ID_HEADER.match(text):
                q_col = cell.column
        if q_col:
            return row[0].row, q_col, a_col
    return None


def _french(question):
    return len(FRENCH.findall(question)) >= 2


def _wording(draft, french):
    if not french:
        return draft["answer"]
    if draft["verdict"] == "No evidence":
        return NO_EVIDENCE_FR + draft["control"] + "."
    verdict = VERDICT_FR.get(draft["verdict"], draft["verdict"])
    body = draft["answer"].split(". ", 1)[1] if ". " in draft["answer"] else draft["answer"]
    return f"{verdict}. {body}"


def fill(ws_obj, source):
    from openpyxl import load_workbook
    from openpyxl.styles import Font, PatternFill

    src = Path(source)
    if not src.is_absolute() and not src.exists():
        src = ws_obj.dir / "questionnaires" / source
    if not src.exists():
        raise SystemExit(f"No file {source}.")
    out = ws_obj.output / f"{src.stem}_filled{src.suffix}"
    shutil.copyfile(src, out)
    wb = load_workbook(out)

    lines, total, flagged, kept = [], 0, 0, 0
    for sheet in wb.worksheets:
        found = _header(sheet)
        if not found:
            lines.append(f"- {sheet.title}: no question column found, left untouched")
            continue
        head, q_col, a_col = found
        last = sheet.max_column
        if a_col is None:
            a_col = last + 1
            sheet.cell(head, a_col, "Answer / Réponse").font = Font(bold=True)
            last = a_col
        extra = list(range(last + 1, last + 1 + len(EXTRA)))
        for col, title in zip(extra, EXTRA):
            sheet.cell(head, col, title).font = Font(bold=True)

        rows = [r for r in range(head + 1, sheet.max_row + 1)
                if len(str(sheet.cell(r, q_col).value or "").strip()) > 15]
        texts = [str(sheet.cell(r, q_col).value).strip() for r in rows]
        groups = {True: [], False: []}
        for r, t in zip(rows, texts):
            groups[_french(t)].append((r, t))
        for french, items in groups.items():
            if not items:
                continue
            model = questionnaire.french_model() if french else questionnaire.MODEL
            drafts = questionnaire.draft_all(ws_obj, [t for _, t in items], model)
            for (r, t), d in zip(items, drafts):
                total += 1
                cell = sheet.cell(r, a_col)
                if cell.value not in (None, ""):
                    kept += 1
                    reason = "customer or earlier answer kept as is; compare with the evidence"
                    needs = True
                else:
                    safecells.put(cell, _wording(d, french))
                    reason, needs = d["review_reason"], d["needs_review"] == "yes"
                if french and not needs:
                    reason, needs = "evidence text is in English: translate before sending", True
                flagged += needs
                cell.fill = PatternFill("solid", fgColor=YELLOW if needs else GREEN)
                safecells.put(sheet.cell(r, extra[0]), d["control"])
                sheet.cell(r, extra[1], d["verdict"])
                safecells.put(sheet.cell(r, extra[2]), reason or "ready")
        lines.append(f"- {sheet.title}: {len(rows)} questions (question column {q_col}, answers in column {a_col})")

    wb.save(out)
    return "\n".join([f"Filled {total} questions: {total - flagged} ready, {flagged} to check "
                      f"({kept} existing answers kept).", *lines, f"Output: {out}",
                      "Original file unchanged. Review every yellow cell before sending."])
