"""The five EBIOS RM workshops as data: each function returns plain lists that the documents and the workbook share.

Inputs are the client files other modules already keep (profile.json, assets.csv, bia.csv, register.csv,
suppliers/suppliers.csv, tech_stack.csv, the latest scan and threat watch) plus one file of its own,
ebios_sources.csv (risk sources and their target objectives), drafted on the first run.
"""
import csv
from datetime import date, timedelta

from . import data as D
from .. import safecells

SRC_COLS = ["id", "risk_source", "target_objective", "motivation", "resources", "activity", "retained", "confirmed"]


def sector(prof):
    s = (prof["answers"].get("sector") or "").lower()
    return "fin" if any(x in s for x in D.FIN_SECTORS) else "saas"


def _int(v, default=1):
    try:
        return int(float(str(v).replace(",", ".")))
    except ValueError:
        return default


def _yes(v):
    return (v or "").strip().lower() in ("yes", "oui", "y", "o")


def role(name, fr):
    return D.ROLES_FR.get(name, name) if fr else name


# ---------------------------------------------------------------- workshop 1
def values(ws, sec, acts, assets, fr):
    """Business values: the BIA activities (processes) plus the sector's key information. Each with its supporting assets."""
    by_key = {}
    for a in assets:
        by_key.setdefault(a["key"], []).append(a)
    names = {a["id"]: f"{a['id']} {a['name']}" for a in assets}
    out = []
    for a in acts:
        sup = [names.get(d, d) for d in a["deps"]]
        out.append({"id": f"BV-{a['id']}", "kind": ("Process", "Processus")[fr], "name": a["name"], "owner": role(a["owner"], fr),
                    "assets": sup, "crit": a["crit"], "act": a, "confirmed": a["confirmed"]})
    for vid, en, f_, keys in D.INFO_VALUES[sec]:
        sup = [f"{x['id']} {x['name']}" for k in keys for x in by_key.get(k, [])]
        if not sup:
            continue
        out.append({"id": vid, "kind": ("Information", "Information")[fr], "name": f_ if fr else en, "owner": "", "assets": list(dict.fromkeys(sup)),
                    "crit": 0, "act": None, "confirmed": False})
    return out


def feared(sec, vals, isms_imp, fr):
    """Feared events with severity: the template level, raised by the BIA impacts and the ISMS risk register."""
    vmap = {v["id"]: v for v in vals}
    out = []
    for fid, vid, crit, en, f_, base, rids, ien, ifr in D.FEARED[sec]:
        v = vmap.get(vid)
        if not v:
            continue
        sev, why = base, [("template", "modèle")[fr] + f" {base}"]
        if v["act"]:
            sev = max(sev, v["act"]["crit"])
            why.append(f"BIA {v['act']['id']} {v['act']['crit']}")
        hit = [(r, isms_imp[r]) for r in rids if r in isms_imp]
        if hit:
            r, i = max(hit, key=lambda x: x[1])
            sev = max(sev, i)
            why.append(("ISMS risk ", "risque SMSI ")[fr] + f"{r} {i}")
        out.append({"id": fid, "value": vid, "vname": v["name"], "crit": D.CRIT[crit][fr], "name": f_ if fr else en, "impacts": ifr if fr else ien,
                    "sev": min(4, sev), "why": ", ".join(why), "isms": rids, "confirmed": False, "owner": v["owner"], "assets": v["assets"]})
    return out


def baseline(ws, fr):
    """Security baseline from the ISO 27001 register: status by theme and the requirements not yet in place."""
    p = ws.dir / "register.csv"
    if not p.exists():
        return None
    with p.open(encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f) if r["framework"] == "ISO 27001"]
    from ..workspace import KNOWLEDGE
    with (KNOWLEDGE / "iso27001_requirements.csv").open(encoding="utf-8-sig") as f:
        txt = {r["id"]: (r["requirement_fr"] if fr else r["requirement"]) for r in csv.DictReader(f)}
    themes = [("Clauses 4-10", "Clauses 4-10", lambda i: not i.startswith("A.")), ("A.5 Organisational", "A.5 Organisationnelles", lambda i: i.startswith("A.5.")),
              ("A.6 People", "A.6 Personnes", lambda i: i.startswith("A.6.")), ("A.7 Physical", "A.7 Physiques", lambda i: i.startswith("A.7.")),
              ("A.8 Technological", "A.8 Technologiques", lambda i: i.startswith("A.8."))]
    score = {"evidenced": 1, "implemented": 0.75, "documented": 0.5, "in progress": 0.25}
    out = []
    for en, f_, test in themes:
        rs = [r for r in rows if test(r["id"]) and r["status"] != "n/a"]
        if not rs:
            continue
        out.append([f_ if fr else en, len(rs), sum(r["status"] == "evidenced" for r in rs), sum(r["status"] in ("implemented", "documented") for r in rs),
                    sum(r["status"] == "in progress" for r in rs), sum(r["status"] == "not started" for r in rs),
                    round(100 * sum(score.get(r["status"], 0) for r in rs) / len(rs))])
    gaps = [[r["id"], txt.get(r["id"], r["requirement"]), {"not started": ("not started", "non commencé"), "in progress": ("in progress", "en cours")}[r["status"]][fr]]
            for r in rows if r["status"] in ("not started", "in progress")]
    status = {r["id"]: r["status"] for r in rows}
    return {"themes": out, "gaps": gaps, "status": status}


# ---------------------------------------------------------------- workshop 2
def sources(ws, sec, fr):
    """Risk source / target objective pairs from ebios_sources.csv (drafted from the sector on the first run)."""
    p = ws.dir / "ebios_sources.csv"
    drafted = not p.exists()
    if drafted:
        with p.open("w", encoding="utf-8", newline="") as f:
            w = safecells.writer(f)
            w.writerow(SRC_COLS)
            for sid, sen, _sf, oen, _of, m, r, a in D.SROV[sec]:
                w.writerow([sid, sen, oen, m, r, a, "", "no"])
    tr = {x[1]: x[2] for t in D.SROV.values() for x in t} | {x[3]: x[4] for t in D.SROV.values() for x in t}
    with p.open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        m, res, act = (max(1, min(4, _int(r.get(k)))) for k in ("motivation", "resources", "activity"))
        total = m + res + act
        ret = (r.get("retained") or "").strip().lower()
        retained = _yes(ret) if ret else total >= 8
        src, obj = r["risk_source"], r["target_objective"]
        out.append({"id": r["id"], "source": tr.get(src, src) if fr else src, "objective": tr.get(obj, obj) if fr else obj,
                    "m": m, "r": res, "a": act, "total": total,
                    "level": (("high", "élevée") if total >= 10 else ("medium", "moyenne") if total >= 8 else ("low", "faible"))[fr],
                    "retained": retained, "forced": bool(ret), "confirmed": _yes(r.get("confirmed"))})
    return out, drafted


# ---------------------------------------------------------------- workshop 3
def ecosystem(ws, sec, prof, fr):
    """Stakeholders scored on dependency, penetration, maturity and trust (1-4). Threat = (dependency x penetration) / (maturity x trust)."""
    parties = []
    sp = ws.dir / "suppliers" / "suppliers.csv"
    if sp.exists():
        with sp.open(encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                s = _int(r.get("data_sensitivity"), 1)
                parties.append({"name": r["supplier"], "cat": "supplier", "dep": min(4, s + 1), "pen": max(1, s), "mat": 2 if s >= 3 else 3, "trust": 2 if s >= 3 else 3})
    else:
        for s in [x.strip() for x in (prof["answers"].get("key_suppliers") or "").split(",") if x.strip()]:
            parties.append({"name": s, "cat": "supplier", "dep": 3, "pen": 2, "mat": 2, "trust": 2})
    hosting = (prof["answers"].get("hosting") or "").lower()
    tp = ws.dir / "tech_stack.csv"
    vendors = {}
    if tp.exists():
        with tp.open(encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                v = vendors.setdefault(r["vendor"], {"host": False, "net": False, "prod": []})
                v["prod"].append(r["product"].lower().split(" (")[0])
                prod = r["product"].lower().split(" (")[0]
                v["host"] |= bool(prod) and (prod in hosting or r["vendor"].lower() in hosting)
                v["net"] |= _yes(r.get("internet_facing"))
    known = {p["name"].lower() for p in parties}
    for name, v in vendors.items():
        if name.lower() in known:
            continue
        parties.append({"name": name, "cat": "cloud", "dep": 4 if v["host"] else 2, "pen": 3 if v["net"] else 2, "mat": 3, "trust": 3, "match": v["prod"]})
    for _k, en, f_, cat, dep, pen, mat, trust in D.SECTOR_PARTIES[sec]:
        parties.append({"name": f_ if fr else en, "cat": cat, "dep": dep, "pen": pen, "mat": mat, "trust": trust, "sector": True})
    for p in parties:
        p["threat"] = round(p["dep"] * p["pen"] / (p["mat"] * p["trust"]), 2)
        p["zone"] = "danger" if p["threat"] >= 2 else "control" if p["threat"] >= 1 else "watch"
        p["catname"] = D.CATEGORY[p["cat"]][fr]
    parties.sort(key=lambda p: -p["threat"])
    return parties


ZONE = {"danger": ("Danger: act now", "Danger : agir maintenant"), "control": ("Control: keep under watch", "Contrôle : surveiller"),
        "watch": ("Watch: acceptable", "Veille : acceptable")}
ECO_MEASURES = {
    "supplier": ("SUPPLIER", "MFA"), "cloud": ("CLOUD", "MFA"), "partner": ("SUPPLIER", "LOGS"), "customer": ("ACCESS", "LOGS"), "oss": ("BUILD",)}


def _related(fs, vals):
    """Supporting assets of the feared events' business values, and of every value that shares an asset with them."""
    mine = {a for f in fs for a in f["assets"]}
    out = set(mine)
    for v in vals:
        if mine & set(v["assets"]):
            out |= set(v["assets"])
    return " ".join(out).lower()


def _on_path(p, text):
    if p.get("sector"):
        return True
    keys = [p["name"].lower()] + p.get("match", [])
    return any(k and k in text for k in keys)


def strategic(sec, pairs, fev, parties, vals, fr):
    keep = {p["id"]: p for p in pairs if p["retained"]}
    fmap = {f["id"]: f for f in fev}
    out = []
    for sid, pid, en, f_, fes, path in D.STRATEGIC[sec]:
        if pid not in keep:
            continue
        fs = [fmap[x] for x in fes if x in fmap]
        if not fs:
            continue
        text = _related(fs, vals)
        via = [p["name"] for p in parties if p["cat"] in path and p["zone"] != "watch" and _on_path(p, text)][:4]
        direct = "direct" in path
        out.append({"id": sid, "pair": keep[pid], "name": f_ if fr else en, "feared": fs, "sev": max(f["sev"] for f in fs),
                    "via": via, "direct": direct, "confirmed": keep[pid]["confirmed"]})
    return out


# ---------------------------------------------------------------- workshop 4
def operational(sec, strat, scan, watch, fr):
    """Attack sequences with ATT&CK techniques. Likelihood rises when the scan or the threat watch shows exploited flaws,
    the same way the ISMS risk register raises R08: +2 for a flaw found on the client's own hosts, +1 for a public alert."""
    on_hosts = [v for v in (scan or {}).get("findings", []) if v.get("exploited")]
    alerts = [f for f in (watch or {}).get("found", []) if f.get("exploited")]
    ransom = any(x.get("ransomware") for x in on_hosts + alerts)
    # the scan (or the watch) already says how fast an exploited flaw must be fixed: the plan keeps that deadline
    src, flaws = (scan, on_hosts) if on_hosts else (watch, alerts)
    fix_by = date.fromisoformat(src["date"]) + timedelta(days=min(f.get("fix_within_days", 7) for f in flaws)) if flaws else None
    smap = {s["id"]: s for s in strat}
    out = []
    for sid, v, tags, rids, steps, meas in D.OPERATIONAL[sec]:
        s = smap.get(sid)
        if not s:
            continue
        bump, why = 0, []
        if "flaw" in tags and on_hosts:
            bump, why = 2, [(f"scan {scan['date']}: {len(on_hosts)} exploited flaw(s) on own hosts",
                             f"scan du {scan['date']} : {len(on_hosts)} faille(s) exploitée(s) sur les hôtes du client")[fr]]
        elif "flaw" in tags and alerts:
            bump, why = 1, [(f"threat watch {watch['date']}: {len(alerts)} exploited flaw(s) in products in use",
                             f"veille du {watch['date']} : {len(alerts)} faille(s) exploitée(s) dans des produits utilisés")[fr]]
        elif "ransom" in tags and ransom:
            bump, why = 1, [("ransomware groups use flaws present here", "des groupes de rançongiciel exploitent des failles présentes ici")[fr]]
        out.append({"id": "OS" + sid[2:], "ss": s, "base": v, "v": min(4, v + bump), "bump": bump, "why": "; ".join(why),
                    "steps": [(D.PHASES[ph][fr], f_ if fr else en, tech) for ph, en, f_, tech in steps],
                    "isms": rids, "measures": meas, "fix_by": fix_by if bump else None, "confirmed": s["confirmed"] and not bump})
    return out, on_hosts, alerts


# ---------------------------------------------------------------- workshop 5
def level(g, v, fr):
    if (g == 4 and v >= 3) or (g >= 3 and v == 4):
        return ("Unacceptable", "Inacceptable")[fr]
    if g * v >= 6:
        return ("Reduce", "À réduire")[fr]
    return ("Acceptable", "Acceptable")[fr]


def treatment(ops, status, lead, day, titles, fr):
    risks, plan = [], {}
    for o in ops:
        g, v = o["ss"]["sev"], o["v"]
        todo = [m for m in o["measures"] if any(status.get(c) != "evidenced" for c in D.MEASURES[m][2]) or (m == "PATCH" and o["bump"])]
        lv = sum(D.MEASURES[m][3] for m in todo)
        lg = sum(D.MEASURES[m][4] for m in todo)
        v2 = max(1, v - min(2, lv))
        g2 = max(1, g - min(1, lg))
        owner = next((f["owner"] for f in o["ss"]["feared"] if f["owner"]), "")
        rid = "RS" + o["id"][2:]
        risks.append({"id": rid, "name": o["ss"]["name"], "g": g, "v": v, "lvl": level(g, v, fr), "g2": g2, "v2": v2, "lvl2": level(g2, v2, fr),
                      "todo": todo, "isms": o["isms"], "owner": owner or lead, "op": o})
        for m in o["measures"]:
            x = plan.setdefault(m, {"key": m, "risks": [], "done": True, "flaws": False, "fix_by": None})
            x["done"] &= m not in todo
            x["flaws"] |= m == "PATCH" and bool(o["bump"])
            if m == "PATCH" and o["fix_by"]:
                x["fix_by"] = o["fix_by"]
            x["risks"].append(rid)
    rows = []
    for i, (m, x) in enumerate(sorted(plan.items(), key=lambda kv: (kv[1]["done"], -len(kv[1]["risks"]))), 1):
        en, f_, ctl, _lv, _lg = D.MEASURES[m]
        due = None if x["done"] else x["fix_by"].isoformat() if x["fix_by"] else (day + timedelta(days=90 if len(x["risks"]) > 1 else 180)).isoformat()
        st = ("In place (evidenced)", "En place (prouvée)")[fr] if x["done"] else \
            ("Proven on paper, but exploited flaws are open: fix them", "Prouvée sur le papier, mais des failles exploitées restent ouvertes : les corriger")[fr] if x["flaws"] else \
            ("To do", "À faire")[fr] if all(status.get(c, "not started") == "not started" for c in ctl) else ("Under way", "En cours")[fr]
        rows.append({"id": f"M{i:02d}", "key": m, "name": f_ if fr else en, "controls": ctl, "ctl_txt": "; ".join(f"{c} {titles.get(c, '')}".strip() for c in ctl),
                     "risks": x["risks"], "status": st, "due": due or "-", "owner": lead})
    return risks, rows
