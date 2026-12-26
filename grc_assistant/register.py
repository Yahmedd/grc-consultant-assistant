"""One evidence register per client: every module reads it, the dashboard shows it.

Sources, in the client's workspace:
  gap.csv          ISO 27001 statuses from the gap analysis (preferred)
  evidence.csv     older per-control evidence list (used when there is no gap.csv)
  aims_gap.csv     ISO 42001 statuses
  ai_systems.csv   AI Act inventory
  suppliers/       supplier tiering and risk registers
  output/          questionnaire results

`build(ws)` merges them into one structure and writes register.csv. NIS2, DORA and
SOC 2 coverage is derived from the ISO 27001 statuses through the mappings, so one
piece of evidence counts everywhere it applies ("gather once, comply many").
"""
import csv
from collections import Counter, defaultdict
from datetime import date, timedelta

from . import gap
from .workspace import KNOWLEDGE, inside
from . import safecells

OLD_STATUS = {"implemented": "implemented", "in progress": "in progress", "missing": "not started"}
TO_QUESTIONNAIRE = {"evidenced": "Implemented", "implemented": "Implemented", "documented": "In progress",
                    "in progress": "In progress", "not started": "Missing", "n/a": "Not applicable"}
FRAMEWORKS = {"NIS2": ("nis2_to_iso27001.csv", "nis2_ref"), "DORA": ("dora_to_iso27001.csv", "dora_ref"),
              "SOC 2": ("soc2_to_iso27001.csv", "tsc_ref"), "GDPR": ("gdpr_to_iso27001.csv", "gdpr_ref")}


def _read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _norm(status):
    s = status.strip().lower()
    return gap.FROM_FR.get(s, OLD_STATUS.get(s, s))


def iso27001(ws):
    """ISO 27001 lines with a normalised status, from gap.csv or evidence.csv. None if neither exists."""
    reqs = {r["id"]: r for r in gap.requirements()}
    if (ws.dir / "gap.csv").exists():
        rows, source = _read(ws.dir / "gap.csv"), "gap.csv"
    elif (ws.dir / "evidence.csv").exists() and _read(ws.dir / "evidence.csv"):
        rows = [{"id": r["annex_a_control"], "status": r["status"], "evidence": r.get("evidence", ""),
                 "owner": r.get("owner", ""), "notes": f"last reviewed {r.get('last_reviewed', '')}".strip()}
                for r in _read(ws.dir / "evidence.csv")]
        source = "evidence.csv"
    else:
        return None
    out = []
    for r in rows:
        req = reqs.get(r["id"])
        if not req:
            continue
        status = _norm(r["status"])
        if source == "evidence.csv" and status == "implemented" and r.get("evidence", "").strip():
            status = "evidenced"  # the old list only holds controls with recorded evidence documents
        out.append({"framework": "ISO 27001", "id": r["id"], "type": req["type"], "theme": req["theme"],
                    "theme_fr": gap.TEXT["fr"]["theme"].get(req["theme"], req["theme"]),
                    "requirement": req["requirement"], "requirement_fr": req.get("requirement_fr", ""),
                    "document": req["mandatory_document"], "document_fr": req.get("mandatory_document_fr", ""),
                    "status": status, "score": gap.SCORE.get(status), "evidence": r.get("evidence", ""),
                    "owner": r.get("owner", ""), "notes": r.get("notes", ""),
                    "justification": r.get("justification", ""), "source": source})
    return out


def control_evidence(ws):
    """Annex A control -> evidence fields in the questionnaire's vocabulary (used by questionnaire.py)."""
    lines = iso27001(ws) or []
    return {r["id"]: {"status": TO_QUESTIONNAIRE.get(r["status"], "Missing"), "evidence": r["evidence"],
                      "owner": r["owner"], "last_reviewed": r["notes"].replace("last reviewed ", "")
                      if r["source"] == "evidence.csv" else "see gap analysis"}
            for r in lines if r["type"] == "control"}


def iso42001(ws):
    path = ws.dir / "aims_gap.csv"
    if not path.exists():
        return None
    from . import ai
    reqs = {r["id"]: r for r in ai.requirements()}
    out = []
    for r in _read(path):
        req = reqs.get(r["id"])
        if not req:
            continue
        status = _norm(r["status"])
        out.append({"framework": "ISO 42001", "id": r["id"], "type": req["type"], "theme": req["theme"],
                    "theme_fr": req["theme_fr"], "requirement": req["requirement"], "requirement_fr": req["requirement_fr"],
                    "document": "", "document_fr": "", "status": status, "score": gap.SCORE.get(status),
                    "evidence": r.get("evidence", ""), "owner": r.get("owner", ""), "notes": r.get("notes", ""),
                    "justification": r.get("justification", ""), "source": "aims_gap.csv",
                    "ai_act": req["ai_act_link"], "iso27001": req["iso27001_link"]})
    return out


PARTIAL_CAP = 50  # a partial mapping proves at most half: the rest is work ISO 27001 does not ask for


def _extras(ws):
    """Client file framework_extras.csv: framework,ref,status,evidence. 'done' lifts the cap on a partial or gap item."""
    p = ws.dir / "framework_extras.csv" if ws else None
    if not p or not p.exists():
        return {}
    return {(r["framework"].strip(), r["ref"].strip()): r for r in _read(p) if r.get("status", "").strip().lower() in ("done", "fait")}


EXC_COLS = ["id", "control", "rule", "reason", "compensating", "owner", "approved_by", "approved_on", "expires", "status"]


def exceptions(ws, asof=None):
    """Accepted deviations from a rule: workspaces/<client>/exceptions.csv. Each has an owner, an approver and an end date.
    State per line: expired, soon (within 30 days), active, closed."""
    p = ws.dir / "exceptions.csv"
    if not p.exists():
        return []
    ref = date.fromisoformat(asof) if isinstance(asof, str) else (asof or date.today())
    out = []
    for r in _read(p):
        st = (r.get("status") or "active").strip().lower()
        try:
            exp = date.fromisoformat(r.get("expires", "").strip())
        except ValueError:
            exp = None
        state = "closed" if st in ("closed", "clos") else "expired" if exp is None or exp < ref else \
            "soon" if (exp - ref).days <= 30 else "active"
        out.append({**{k: r.get(k, "") for k in EXC_COLS}, "state": state})
    return out


def coverage(iso_lines, ws=None):
    """NIS2, DORA, SOC 2 and GDPR requirements scored through their mapped ISO 27001 controls.
    The mapping type matters: Full = scored from the controls; Partial = capped at 50 % until the extra work
    is recorded as done in framework_extras.csv; Gap = 0 until that work is done (then 100)."""
    score = {r["id"]: (r["score"] or 0) for r in iso_lines if r["status"] != "n/a"}
    known = {r["id"] for r in iso_lines}
    extras = _extras(ws)
    result = {}
    for fw, (file_name, col) in FRAMEWORKS.items():
        items = []
        for row in _read(KNOWLEDGE / file_name):
            rel = (row.get("coverage") or "Full").strip()
            if rel.upper() == "N/A":  # applies to others (e.g. DORA Art. 31-44: critical providers, supervisors)
                continue
            rel = rel.capitalize()
            ctls = [c.strip() for c in row["iso27001_annex_a"].split(";") if c.strip() and c.strip() != "-"]
            ctls = [c for c in ctls if c in known]
            done = (fw, row[col].strip()) in extras
            if rel == "Gap" or not ctls:
                if rel != "Gap":
                    continue
                s = 100.0 if done else 0.0
            else:
                s = sum(score.get(c, 0) for c in ctls) / len(ctls)
                if rel == "Partial" and not done:
                    s = min(s, PARTIAL_CAP)
            items.append({"ref": row[col], "controls": ctls, "score": round(s, 1), "relation": rel,
                          "extra": row.get("what_iso27001_does_not_cover", ""), "extra_done": done})
        if items:
            result[fw] = {"pct": round(sum(i["score"] for i in items) / len(items), 1), "items": items,
                          "met": sum(i["score"] >= 75 for i in items),
                          "partial": sum(0 < i["score"] < 75 for i in items),
                          "gap": sum(i["score"] == 0 for i in items),
                          "capped": sum(i["relation"] == "Partial" and not i["extra_done"] for i in items)}
    return result


def ai_systems(ws, lang="en"):
    path = ws.dir / "ai_systems.csv"
    if not path.exists():
        return None
    from . import ai
    out = []
    for s in _read(path):
        cat, why, obl = ai.classify(s, lang)
        dates = [d for k, d in obl if k != "literacy"]
        main = max(dates) if cat == "high" and dates else (min(dates) if dates else ai.DATES["literacy"])
        out.append({"id": s["id"], "name": s["name"], "role": s.get("role", ""), "category": cat,
                    "why": "; ".join(why), "deadline": main.isoformat(), "owner": s.get("owner", ""),
                    "obligations": len(obl)})
    return out


def suppliers(ws):
    path = ws.dir / "suppliers" / "suppliers.csv"
    if not path.exists():
        return None
    from . import supplier
    out = []
    for s in _read(path):
        score, tier = supplier.tier(s)
        slug = s["supplier"].lower().replace(" ", "-")
        risks = inside(ws.dir / "suppliers" / "risks", f"{slug}.csv")  # None: the name points to another folder
        levels, residual, items = Counter(), Counter(), []
        if risks and risks.exists():
            for r in _read(risks):
                levels[supplier.level(int(r["likelihood"]), int(r["impact"]))] += 1
                residual[supplier.level(int(r["residual_likelihood"]), int(r["residual_impact"]))] += 1
                items.append({"id": r["risk_id"], "scenario": r["scenario"].split(". ")[0].rstrip("."),
                              "l": int(r["likelihood"]), "i": int(r["impact"]),
                              "rl": int(r["residual_likelihood"]), "ri": int(r["residual_impact"])})
        out.append({"name": s["supplier"], "service": s["service"], "tier": tier, "score": score,
                    "owner": s.get("business_owner", ""), "status": s.get("status", ""),
                    "risks": sum(levels.values()), "high_risks": levels["Critical"] + levels["High"],
                    "residual_high": residual["Critical"] + residual["High"], "risk_items": items})
    return out


def questionnaires(ws):
    out = []
    for p in sorted(ws.output.glob("*_answers.csv")):
        rows = _read(p)
        out.append({"file": p.name, "questions": len(rows),
                    "to_check": sum(r.get("needs_review") == "yes" for r in rows)})
    try:
        from openpyxl import load_workbook
    except ImportError:
        load_workbook = None
    for p in sorted(ws.output.glob("*_filled.xlsx")) if load_workbook else []:
        total = check = 0
        for sheet in load_workbook(p).worksheets:
            for row in sheet.iter_rows():
                for c in row:
                    rgb = (c.fill.fgColor.rgb or "") if c.fill and c.fill.fill_type == "solid" else ""
                    if rgb.endswith("C6EFCE") or rgb.endswith("FFEB9C"):
                        total += 1
                        check += rgb.endswith("FFEB9C")
        out.append({"file": p.name, "questions": total, "to_check": check})
    return out or None


def actions(ws, lines, start, lang="en"):
    """Dated actions from the ISO 27001 and ISO 42001 lines, same rules as the gap analysis."""
    t = gap.TEXT[lang]
    out = []
    for r in lines:
        p = gap._priority({"type": r["type"]}, {"status": r["status"], "justification": r["justification"]})
        if p:
            out.append({"priority": p, "framework": r["framework"], "id": r["id"],
                        "requirement": r["requirement_fr"] if lang == "fr" and r["requirement_fr"] else r["requirement"],
                        "status": r["status"], "action": t["action"][r["status"]],
                        "owner": r["owner"] or "", "due": (start + timedelta(days=gap.DAYS[p])).isoformat()})
    return sorted(out, key=lambda a: (a["priority"], a["due"]))


def build(ws, start=None, lang="en"):
    start = date.fromisoformat(start) if isinstance(start, str) else (start or date.today())
    iso = iso27001(ws)
    aims = iso42001(ws)
    lines = (iso or []) + (aims or [])
    data = {"client": ws.name, "fictional": ws.fictional, "date": start.isoformat(), "lang": lang,
            "iso27001": iso, "iso42001": aims, "coverage": coverage(iso, ws) if iso else {},
            "ai": ai_systems(ws, lang), "suppliers": suppliers(ws), "questionnaires": questionnaires(ws),
            "actions": actions(ws, lines, start, lang), "exceptions": exceptions(ws, start)}
    links = defaultdict(list)
    for fw, cov in data["coverage"].items():
        for item in cov["items"]:
            for c in item["controls"]:
                links[c].append(f"{fw} {item['ref']}")
    with open(ws.dir / "register.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = safecells.writer(f)
        w.writerow(["framework", "id", "requirement", "status", "evidence", "owner", "also_covers", "source"])
        for r in lines:
            also = "; ".join(links.get(r["id"], [])) if r["framework"] == "ISO 27001" else \
                "; ".join(x for x in (f"AI Act {r.get('ai_act', '')}" if r.get("ai_act") else "",
                                      f"ISO 27001 {r.get('iso27001')}" if r.get("iso27001") not in (None, "", "-") else "") if x)
            w.writerow([r["framework"], r["id"], r["requirement"], r["status"], r["evidence"], r["owner"], also, r["source"]])
    return data
