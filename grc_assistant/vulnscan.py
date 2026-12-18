"""Import a vulnerability scan export and cross it with the flaws attackers are using now.

Usage: assistant.py scan <client> <file.csv> [--fr]
Reads a CSV export from OpenVAS / Greenbone or Nessus (columns found by name, so other scanners with
similar columns work too). The scan itself is run by the client or under their written authorisation;
this command only reads the export file.
Each finding is checked against the CISA Known Exploited Vulnerabilities catalog (the whole catalog, any date):
  exploited + critical or used by ransomware: fix within 3 days; exploited: 7; critical: 14; high: 30; medium: 90.
Low and informational findings are counted, not listed.
It also compares with the previous import: new, still open, fixed.
Writes output/scan_<date>.md and checks/scan_<date>.json (proof for ISO 27001 A.8.8).
"""
import csv
import json
import re
from datetime import date
from pathlib import Path

from . import gap, watch

COLS = {  # our name: possible column names in scanner exports (lower case)
    "host": ["ip", "host", "ip address", "asset"],
    "hostname": ["hostname", "dns name", "fqdn", "netbios name"],
    "name": ["nvt name", "name", "plugin name", "vulnerability", "title"],
    "cve": ["cves", "cve", "cve ids"],
    "cvss": ["cvss", "cvss v3.0 base score", "cvss v3 base score", "cvss v2.0 base score", "cvss score", "score"],
    "risk": ["severity", "risk", "risk factor"],
    "port": ["port"],
    "solution": ["solution"],
}
CVE = re.compile(r"CVE-\d{4}-\d{4,}")
DAYS = {"critical": 14, "high": 30, "medium": 90}


def _col(head, key):
    low = {h.strip().lower(): h for h in head}
    for c in COLS[key]:
        if c in low:
            return low[c]
    return None


def _level(cvss, risk):
    try:
        s = float(cvss)
        return "critical" if s >= 9 else "high" if s >= 7 else "medium" if s >= 4 else "low" if s > 0 else "info"
    except (TypeError, ValueError):
        r = (risk or "").strip().lower()
        return r if r in ("critical", "high", "medium", "low") else "info"


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return []
    head = rows[0].keys()
    c = {k: _col(head, k) for k in COLS}
    if not c["host"] or not c["name"]:
        raise ValueError("no host or vulnerability-name column found: is this an OpenVAS or Nessus CSV export?")
    out = []
    for r in rows:
        g = lambda k: (r.get(c[k]) or "").strip() if c[k] else ""
        out.append({"host": g("hostname") or g("host"), "port": g("port"), "name": g("name"), "cves": sorted(set(CVE.findall(g("cve") + " " + g("name")))),
                    "cvss": g("cvss"), "level": _level(g("cvss"), g("risk")), "solution": g("solution")[:300]})
    return out


def analyse(ws, rows, asof=None):
    body, got = watch._get(watch.KEV, "cisa_kev")
    kev = {v["cveID"]: v for v in json.loads(body)["vulnerabilities"]} if body else {}
    # one line per vulnerability, with the hosts it was found on
    vulns = {}
    for r in rows:
        if r["level"] in ("low", "info"):
            continue
        v = vulns.setdefault(r["name"], {"name": r["name"], "cves": set(), "hosts": set(), "level": r["level"], "cvss": r["cvss"], "solution": r["solution"]})
        v["cves"].update(r["cves"])
        v["hosts"].add(r["host"] + (f":{r['port']}" if r["port"] and r["port"] not in ("general/tcp", "0") else ""))
    out = []
    for v in vulns.values():
        hits = [kev[c] for c in v["cves"] if c in kev]
        ransom = any(h.get("knownRansomwareCampaignUse") == "Known" for h in hits)
        days = (3 if (v["level"] == "critical" or ransom) else 7) if hits else DAYS[v["level"]]
        out.append({**v, "cves": sorted(v["cves"]), "hosts": sorted(v["hosts"]), "exploited": bool(hits), "ransomware": ransom,
                    "kev_due": min((h.get("dueDate", "") for h in hits), default=""), "fix_within_days": days})
    out.sort(key=lambda v: (v["fix_within_days"], -len(v["hosts"]), v["name"]))
    counts = {lvl: sum(r["level"] == lvl for r in rows) for lvl in ("critical", "high", "medium", "low", "info")}
    return {"date": (asof or date.today()).isoformat(), "kev_date": got, "findings": out, "counts": counts,
            "hosts": len({r["host"] for r in rows})}


def _previous(ws, today):
    files = [f for f in sorted((ws.dir / "checks").glob("scan_*.json")) if f.stem != f"scan_{today}"] if (ws.dir / "checks").exists() else []
    return json.loads(files[-1].read_text(encoding="utf-8")) if files else None


def latest(ws, asof=None, max_age=45):
    files = sorted((ws.dir / "checks").glob("scan_*.json")) if (ws.dir / "checks").exists() else []
    if not files:
        return None
    s = json.loads(files[-1].read_text(encoding="utf-8"))
    return s if ((asof or date.today()) - date.fromisoformat(s["date"])).days <= max_age else None


def run(ws, file=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    t = lambda en, f_: f_ if fr else en
    if not file:
        return t(f"Usage: assistant.py scan {ws.slug} <export.csv>  (OpenVAS/Greenbone or Nessus CSV export)",
                 f"Usage : assistant.py scan {ws.slug} <export.csv>  (export CSV OpenVAS/Greenbone ou Nessus)")
    p = Path(file)
    if not p.is_absolute() and not p.exists():
        p = ws.dir / file
    if not p.exists():
        return f"{ws.label}: file not found: {file}"
    res = analyse(ws, read(p))
    res["file"] = p.name
    prev = _previous(ws, res["date"])
    key = lambda v: v["name"]
    if prev:
        before = {key(v): v for v in prev["findings"]}
        now = {key(v) for v in res["findings"]}
        for v in res["findings"]:
            v["trend"] = "open" if key(v) in before else "new"
        res["fixed"] = [v["name"] for k, v in before.items() if k not in now]
        res["previous"] = prev["date"]
    (ws.dir / "checks").mkdir(exist_ok=True)
    (ws.dir / "checks" / f"scan_{res['date']}.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")

    F = res["findings"]
    ex = [v for v in F if v["exploited"]]
    lv = {"critical": t("critical", "critique"), "high": t("high", "élevée"), "medium": t("medium", "moyenne")}
    c = res["counts"]
    md = [f"# {t('Vulnerability scan', 'Scan de vulnérabilités')}{' :' if fr else ':'} {ws.name}", "",
          f"_{res['date']} · {t('file', 'fichier')} {res['file']} · {res['hosts']} {t('hosts', 'hôtes')} · "
          f"{t('exploited list', 'liste des failles exploitées')} CISA KEV ({res['kev_date']})_", "",
          f"## {t('In short', 'En bref')}", "",
          t(f"- **{len(ex)}** of the {len(F)} vulnerabilities found are being used by attackers right now: fix these first.",
            f"- **{len(ex)}** des {len(F)} vulnérabilités trouvées sont exploitées par des attaquants en ce moment : à corriger en premier."),
          t(f"- Findings by severity: {c['critical']} critical, {c['high']} high, {c['medium']} medium ({c['low'] + c['info']} low or informational, not listed).",
            f"- Résultats par gravité : {c['critical']} critiques, {c['high']} élevés, {c['medium']} moyens ({c['low'] + c['info']} faibles ou informatifs, non listés).")]
    if prev:
        new = sum(v.get("trend") == "new" for v in F)
        md.append(t(f"- Since the scan of {prev['date']}: **{len(res['fixed'])} fixed**, {new} new, {len(F) - new} still open.",
                    f"- Depuis le scan du {prev['date']} : **{len(res['fixed'])} corrigées**, {new} nouvelles, {len(F) - new} toujours ouvertes."))
    md += ["", f"## {t('What to fix, in order', 'Quoi corriger, dans l’ordre')}", "",
           f"| {t('Fix within', 'Corriger sous')} | {t('Vulnerability', 'Vulnérabilité')} | {t('Hosts', 'Hôtes')} | {t('Why', 'Pourquoi')} |" + (f" {t('Trend', 'Évolution')} |" if prev else ""),
           "|---|---|---|---|" + ("---|" if prev else "")]
    for v in F:
        why = [lv[v["level"]] + (f" (CVSS {v['cvss']})" if v["cvss"] else "")]
        if v["exploited"]:
            why.insert(0, t("**attackers use it now**", "**exploitée en ce moment**"))
        if v["ransomware"]:
            why.insert(1, t("used by ransomware", "utilisée par des rançongiciels"))
        hosts = ", ".join(v["hosts"][:4]) + (f" +{len(v['hosts']) - 4}" if len(v["hosts"]) > 4 else "")
        md.append(f"| **{v['fix_within_days']} {t('days', 'jours')}** | {v['name'][:90]}{' (' + ', '.join(v['cves'][:3]) + ')' if v['cves'] else ''} | {hosts} | {', '.join(why)} |"
                  + (f" {t('new', 'nouvelle') if v.get('trend') == 'new' else t('still open', 'toujours ouverte')} |" if prev else ""))
    if prev and res["fixed"]:
        md += ["", f"**{t('Fixed since last scan', 'Corrigées depuis le dernier scan')}:** " + "; ".join(res["fixed"])]
    md += ["", t("The deadlines follow the rule in the vulnerability management policy: 3 days for an exploited critical flaw, 7 for any exploited flaw, then 14 / 30 / 90 days by severity. "
                 "This report and checks/scan_*.json are proof for ISO 27001 A.8.8.",
                 "Les délais suivent la règle de la politique de gestion des vulnérabilités : 3 jours pour une faille critique exploitée, 7 pour toute faille exploitée, puis 14 / 30 / 90 jours selon la gravité. "
                 "Ce rapport et checks/scan_*.json servent de preuve pour l'ISO 27001 A.8.8.")]
    out = ws.output / f"scan_{res['date']}{gap._sfx(lang)}.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    return (f"{ws.label}: {len(F)} " + t("vulnerabilities", "vulnérabilités") + f", {len(ex)} " + t("exploited now", "exploitées") +
            (f", {len(res['fixed'])} " + t("fixed since", "corrigées depuis le") + f" {prev['date']}" if prev else "") + f". Written: output/{out.name}")
