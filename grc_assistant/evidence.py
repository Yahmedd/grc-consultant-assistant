"""Evidence request list: the documents to ask the client for, chosen from what applies to them.

One document often serves several laws (an incident procedure covers GDPR, NIS2 and DORA), so each
line says everything it supports. Documents already proven in the register are marked as received.
When the client sends the Excel back, their statuses are kept on the next run.
"""
import csv
import json

from . import gap, register
from .workspace import KNOWLEDGE
from . import safecells

STATUS = {"en": ["To send", "Sent", "Not available", "Not applicable", "Received"],
          "fr": ["À envoyer", "Envoyé", "Indisponible", "Non applicable", "Reçu"]}
NAMES = {"gdpr": "GDPR", "ukgdpr": "UK GDPR", "tn_dp": "Law 2004-63", "ma_dp": "Law 09-08", "dora": "DORA", "dora_tp": "DORA",
         "nis2": "NIS2", "pci": "PCI DSS", "cra": "CRA", "aiact": "AI Act", "iso42001": "ISO 42001", "hds": "HDS", "soc2": "SOC 2",
         "lpm": "LPM", "secnumcloud": "SecNumCloud", "tn_cyber": "Decree-law 2023-17", "ma_cyber": "Law 05-20"}
DUE = {1: 14, 2: 30}


def _catalog():
    with open(KNOWLEDGE / "evidence_catalog.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _previous(path):
    """Statuses and comments the client already wrote in a returned file."""
    if not path.exists():
        return {}
    from openpyxl import load_workbook
    out = {}
    for row in load_workbook(path, data_only=True).active.iter_rows(min_row=5, values_only=True):
        if row and row[0]:
            out[row[0]] = {"owner": row[6] or "", "status": row[7] or "", "comment": row[8] or ""}
    return out


def build_list(ws, lang):
    prof = ws.dir / "profile.json"
    if not prof.exists():
        raise SystemExit(f"Scope the client first: assistant.py intake {ws.slug} init, then assistant.py intake {ws.slug}")
    keys = {x["key"] for x in json.loads(prof.read_text(encoding="utf-8"))["applies"]}
    iso = {r["id"]: r for r in (register.iso27001(ws) or [])}
    fr = lang == "fr"
    out = []
    for d in _catalog():
        fws = [k.strip() for k in d["frameworks"].split(";")]
        hit = [k for k in fws if k in keys] if fws != ["all"] else ["iso27001"]
        if not hit:
            continue
        ctl = [c.strip() for c in d["iso27001"].split(";")]
        lines = [iso[c] for c in ctl if c in iso]
        proven = bool(lines) and all(r["status"] == "evidenced" for r in lines)
        seen = "; ".join(sorted({r["evidence"] for r in lines if r["evidence"]}))
        why = "ISO 27001" if fws == ["all"] else ", ".join(dict.fromkeys(NAMES.get(k, k) for k in hit))
        if fws == ["all"]:
            extra = [NAMES[k] for k in ("gdpr", "nis2", "dora") if k in keys and any(c in ("A.5.24", "A.5.26") for c in ctl)]
            why = ", ".join(["ISO 27001"] + extra)
        out.append({"id": d["id"], "priority": int(d["priority"]), "document": d["document_fr"] if fr else d["document"],
                    "why": why, "controls": ", ".join(ctl), "good": d["good_fr"] if fr else d["good"],
                    "received": proven, "seen": seen})
    out.sort(key=lambda x: (x["received"], x["priority"], x["id"]))
    return out


def run(ws, start=None, lang=None):
    from datetime import date, timedelta
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    start = date.fromisoformat(start) if start else date.today()
    items = build_list(ws, lang)
    path = ws.output / f"evidence_request{gap._sfx(lang)}.xlsx"
    prev = _previous(path)
    st = STATUS[lang]
    wb = Workbook()
    s = wb.active
    s.title = "Documents"
    s["A1"] = ("Liste des documents demandés" if fr else "Evidence request list") + f" · {ws.name}"
    s["A1"].font = Font(bold=True, size=14)
    s["A2"] = ("Merci de déposer chaque document dans le dossier partagé et de mettre à jour la colonne Statut. "
               "Les lignes marquées Reçu sont déjà couvertes." if fr else
               "Please put each document in the shared folder and update the Status column. Lines marked Received are already covered.")
    head = (["Réf.", "Priorité", "Document", "Pourquoi (référentiels)", "Ce qu'on attend", "Échéance", "Responsable client", "Statut", "Commentaire"]
            if fr else ["Ref", "Priority", "Document", "Why (frameworks)", "What good looks like", "Due", "Client owner", "Status", "Comment"])
    for c, h in enumerate(head, 1):
        cell = s.cell(4, c, h)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1B64BE")
    dv = DataValidation(type="list", formula1='"' + ",".join(st) + '"', allow_blank=True)
    s.add_data_validation(dv)
    counts = {"received": 0, "sent": 0, "open": 0}
    for i, x in enumerate(items, 5):
        p = prev.get(x["id"], {})
        status = st[4] if x["received"] else (p.get("status") or st[0])
        state = "received" if status in (st[4], STATUS["en"][4]) else "sent" if status in (st[1], STATUS["en"][1]) else "open"
        counts[state] += 1
        x["status"], x["state"] = status, state
        due = (start + timedelta(days=DUE[x["priority"]])).isoformat()
        x["due"] = due
        vals = [x["id"], f"P{x['priority']}", x["document"], x["why"], x["good"], due, p.get("owner", ""), status,
                p.get("comment") or (("Vu : " if fr else "Seen: ") + x["seen"] if x["seen"] else "")]
        for c, v in enumerate(vals, 1):
            cell = s.cell(i, c, v)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        dv.add(s.cell(i, 8))
        if state == "received":
            for c in range(1, 10):
                s.cell(i, c).fill = PatternFill("solid", fgColor="E3F4E6")
    for letter, w in zip("ABCDEFGHI", (8, 9, 44, 24, 48, 12, 20, 14, 36)):
        s.column_dimensions[letter].width = w
    s.freeze_panes = "C5"
    safecells.as_text(wb)
    wb.save(path)

    md = [f"# {'Liste des documents demandés' if fr else 'Evidence request list'}: {ws.name}", "",
          (f"{len(items)} documents, {counts['received']} déjà reçus, {counts['open'] + counts['sent']} à obtenir. "
           "P1 sous 14 jours, P2 sous 30 jours." if fr else
           f"{len(items)} documents, {counts['received']} already received, {counts['open'] + counts['sent']} to collect. "
           "P1 within 14 days, P2 within 30 days."), ""]
    md += [f"| {' | '.join(head[:6] + [head[7]])} |", "|---|---|---|---|---|---|---|"]
    md += [f"| {x['id']} | P{x['priority']} | {x['document']} | {x['why']} | {x['good']} | {x['due']} | {x['status']} |" for x in items]
    (ws.output / f"evidence_request{gap._sfx(lang)}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    summary = {"total": len(items), **counts, "items": [{k: x[k] for k in ("id", "priority", "document", "why", "due", "state")} for x in items]}
    (ws.dir / f"evidence_request{gap._sfx(lang)}.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    return (f"{ws.label}: {len(items)} documents to request ({counts['received']} already received). "
            f"Written: output/{path.name} (send it to the client) and output/{path.stem}.md")
