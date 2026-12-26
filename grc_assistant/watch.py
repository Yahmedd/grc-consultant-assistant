"""Threat watch: public official alerts matched against the products the client uses.

Usage: assistant.py watch <client> [days] [--fr]      (days: look-back window, default 7 for a weekly watch)
Sources (public, official, read-only):
  - CISA Known Exploited Vulnerabilities catalog (flaws attackers are using now)
  - CERT-FR alerts and advisories (French government CERT, ANSSI)
The client's products are listed in workspaces/<client>/tech_stack.csv (a first draft comes from the intake).
Nothing touches the client's systems: this tells which products to check and patch first; a vulnerability scan confirms.
Writes output/watch_<date>.md and checks/watch_<date>.json (dated proof for ISO 27001 A.5.7 threat intelligence and A.8.8).
"""
import csv
import json
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta
from email.utils import parsedate_to_datetime

from . import gap
from .workspace import WORKSPACES
from . import safecells

KEV = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
CERTFR = {"alerte": "https://www.cert.ssi.gouv.fr/alerte/feed/", "avis": "https://www.cert.ssi.gouv.fr/avis/feed/"}
STACK_COLS = ["vendor", "product", "keywords", "internet_facing", "owner", "notes"]
CACHE = WORKSPACES / "_feeds"  # under workspaces/: ignored by git


def _get(url, name):
    """Fetch a public feed once a day; fall back to the last copy when offline."""
    CACHE.mkdir(parents=True, exist_ok=True)
    today = CACHE / f"{name}_{date.today()}"
    if today.exists():
        return today.read_bytes(), date.today().isoformat()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "grc-assistant-threat-watch"})
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
        today.write_bytes(body)
        for old in CACHE.glob(f"{name}_*"):
            if old != today:
                old.unlink()
        return body, date.today().isoformat()
    except OSError:
        last = sorted(CACHE.glob(f"{name}_*"))
        if last:
            return last[-1].read_bytes(), last[-1].name.split("_")[-1]
        return None, None


def _stack(ws):
    p = ws.dir / "tech_stack.csv"
    if not p.exists():
        prof = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8")) if (ws.dir / "profile.json").exists() else {"answers": {}}
        hosting = [h.strip() for h in (prof["answers"].get("hosting") or "").split(",") if h.strip()]
        with p.open("w", encoding="utf-8", newline="") as f:
            w = safecells.writer(f)
            w.writerow(STACK_COLS)
            for h in hosting:
                w.writerow([h.split()[0], h, "", "yes", "", "from the intake: check the exact services used"])
            w.writerow(["[TO COMPLETE]", "firewall / VPN, email, laptops OS, servers, business apps", "", "", "",
                        "one line per product; keywords = other names (e.g. FortiOS;FortiGate)"])
    with p.open(encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f) if r.get("vendor") and not r["vendor"].startswith("[")]


def _terms(s):
    return [x.strip().lower() for x in ([s.get("product", "")] + (s.get("keywords") or "").split(";")) if x.strip()]


def _kev_match(item, stack):
    v, p = item.get("vendorProject", "").lower(), item.get("product", "").lower()
    for s in stack:
        if s["vendor"].lower() in v or v in s["vendor"].lower():
            terms = _terms(s)
            if not terms or any(t in p or p in t for t in terms):
                return s
    return None


def _certfr_match(title, stack):
    t = title.lower()
    for s in stack:
        if s["vendor"].lower() in t and (not _terms(s) or any(x in t for x in _terms(s)) or "produits " + s["vendor"].lower() in t):
            return s
    return None


def scan(ws, days=7, asof=None):
    ref = asof or date.today()
    since = ref - timedelta(days=days)
    stack = _stack(ws)
    found, sources = [], {}
    body, got = _get(KEV, "cisa_kev")
    if body:
        sources["CISA KEV"] = got
        for it in json.loads(body).get("vulnerabilities", []):
            try:
                added = date.fromisoformat(it["dateAdded"])
            except (KeyError, ValueError):
                continue
            if not (since <= added <= ref):
                continue
            s = _kev_match(it, stack)
            if s:
                found.append({"source": "CISA KEV", "id": it["cveID"], "date": it["dateAdded"], "product": f"{it['vendorProject']} {it['product']}",
                              "title": it.get("vulnerabilityName", ""), "detail": it.get("shortDescription", ""),
                              "ransomware": it.get("knownRansomwareCampaignUse", "") == "Known", "exploited": True,
                              "link": f"https://nvd.nist.gov/vuln/detail/{it['cveID']}", "stack": s["product"],
                              "exposed": (s.get("internet_facing") or "").lower() in ("yes", "oui"), "owner": s.get("owner", "")})
    for kind, url in CERTFR.items():
        body, got = _get(url, f"certfr_{kind}")
        if not body:
            continue
        sources[f"CERT-FR {kind}"] = got
        for it in ET.fromstring(body).iter("item"):
            title, link = it.findtext("title", ""), it.findtext("link", "")
            try:
                pub = parsedate_to_datetime(it.findtext("pubDate", "")).date()
            except (TypeError, ValueError):
                continue
            if not (since <= pub <= ref):
                continue
            s = _certfr_match(title, stack)
            if s:
                found.append({"source": f"CERT-FR {kind}", "id": link.rstrip("/").split("/")[-1], "date": pub.isoformat(), "product": s["product"],
                              "title": title, "detail": it.findtext("description", ""), "ransomware": False, "exploited": kind == "alerte",
                              "link": link, "stack": s["product"], "exposed": (s.get("internet_facing") or "").lower() in ("yes", "oui"),
                              "owner": s.get("owner", "")})
    for f in found:  # how fast: exploited and internet-facing first
        f["fix_within_days"] = 3 if (f["exploited"] and f["exposed"]) else 7 if f["exploited"] else 14 if f["exposed"] else 30
    found.sort(key=lambda f: (f["fix_within_days"], f["date"]))
    return {"date": ref.isoformat(), "days": days, "stack": [s["product"] for s in stack], "sources": sources, "found": found}


def latest(ws, asof=None, max_age=30):
    """Most recent watch result for the client, if not older than max_age days (used by the risk register)."""
    files = sorted((ws.dir / "checks").glob("watch_*.json")) if (ws.dir / "checks").exists() else []
    if not files:
        return None
    w = json.loads(files[-1].read_text(encoding="utf-8"))
    ref = asof or date.today()
    return w if (ref - date.fromisoformat(w["date"])).days <= max_age else None


def run(ws, days=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    days = int(days) if days and str(days).isdigit() else 7
    res = scan(ws, days)
    if not res["stack"]:
        return (f"{ws.label}: complétez d'abord workspaces/{ws.slug}/tech_stack.csv (les produits utilisés)." if fr else
                f"{ws.label}: fill workspaces/{ws.slug}/tech_stack.csv first (the products the client uses).")
    if not res["sources"]:
        return f"{ws.label}: no feed reachable and no cached copy. Check the internet connection."
    (ws.dir / "checks").mkdir(exist_ok=True)
    js = ws.dir / "checks" / f"watch_{res['date']}.json"
    js.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    t = lambda en, f_: f_ if fr else en
    md = [f"# {t('Threat watch', 'Veille menaces')}{' :' if fr else ':'} {ws.name}", "",
          t(f"_{res['date']} · last {days} days · sources: ", f"_{res['date']} · {days} derniers jours · sources : ") +
          ", ".join(f"{k} ({v})" for k, v in res["sources"].items()) + "_", "",
          t("Public official alerts matched against the products this client uses. Nothing was run on the client's systems: "
            "check whether the version in use is affected, then patch. A vulnerability scan confirms.",
            "Alertes officielles publiques rapprochées des produits utilisés par le client. Rien n'a été lancé sur les systèmes du client : "
            "vérifier si la version utilisée est concernée, puis corriger. Un scan de vulnérabilités confirme."), "",
          t(f"**Products watched ({len(res['stack'])}):** ", f"**Produits surveillés ({len(res['stack'])}) :** ") + ", ".join(res["stack"]), ""]
    if not res["found"]:
        md.append(t("Nothing new for these products in this period.", "Rien de nouveau pour ces produits sur la période."))
    else:
        md += [f"| {t('Fix within', 'Corriger sous')} | {t('Product', 'Produit')} | {t('What', 'Quoi')} | {t('Why it matters', 'Pourquoi c’est important')} | {t('Source', 'Source')} |",
               "|---|---|---|---|---|"]
        for f in res["found"]:
            why = []
            if f["exploited"]:
                why.append(t("attackers use it now", "déjà exploitée par des attaquants"))
            if f["ransomware"]:
                why.append(t("used by ransomware groups", "utilisée par des groupes de rançongiciel"))
            if f["exposed"]:
                why.append(t("system reachable from the internet", "système accessible depuis internet"))
            md.append(f"| **{f['fix_within_days']} {t('days', 'jours')}** | {f['stack']} | {f['id']}: {f['title'][:110]} | "
                      f"{', '.join(why) or t('advisory', 'avis')} | [{f['source']}]({f['link']}) |")
    md += ["", t("Proof for ISO 27001 A.5.7 (threat intelligence) and A.8.8 (technical vulnerabilities): ",
                 "Preuve pour l'ISO 27001 A.5.7 (renseignement sur les menaces) et A.8.8 (vulnérabilités techniques) : ") + f"`checks/{js.name}`."]
    out = ws.output / f"watch_{res['date']}{gap._sfx(lang)}.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    urgent = sum(f["fix_within_days"] <= 7 for f in res["found"])
    return (f"{ws.label}: {len(res['found'])} " + t("match(es)", "correspondance(s)") + f", {urgent} " + t("to fix within 7 days", "à corriger sous 7 jours") +
            f". Written: output/{out.name}")
