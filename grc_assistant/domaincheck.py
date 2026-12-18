"""Email and domain posture check: passive, read-only, on domains the client authorised in writing.

Usage: assistant.py domain <client> <domain> [--fr]
The domain must be listed in workspace.json under "authorised_domains", for example:
  "authorised_domains": [{"domain": "client.fr", "ref": "Engagement letter 2027-01-10, section 4"}]
Checks (public records and the public website only, no scanning):
  SPF, DMARC, a few common DKIM selectors, MTA-STS, HTTPS certificate (expiry, TLS version), security.txt.
Writes output/domain_<domain>_<date>.md and checks/domain_<domain>_<date>.json (dated proof for the register).
"""
import json
import re
import socket
import ssl
import subprocess
import urllib.request
from datetime import date, datetime, timezone

from . import gap

DKIM_SELECTORS = ["default", "google", "selector1", "selector2", "k1", "s1", "mail", "dkim"]
CONTROLS = {"spf": ["A.5.14", "A.8.20"], "dmarc": ["A.5.14", "A.8.20"], "dkim": ["A.5.14", "A.8.24"], "mtasts": ["A.5.14", "A.8.24"],
            "tls": ["A.8.24", "A.8.20"], "cert": ["A.8.24", "A.8.9"], "securitytxt": ["A.5.5", "A.8.8"]}


def _txt(name):
    """TXT records through the system resolver (Windows nslookup): no extra package, nothing installed."""
    try:
        out = subprocess.run(["nslookup", "-type=TXT", name], capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.TimeoutExpired):
        return []
    # keep only answers whose owner is the exact name asked (nslookup may print other names)
    recs = re.findall(r'^(\S+)\s+text =\s*((?:\s*"[^"]*")+)', out, re.M)
    return ["".join(re.findall(r'"([^"]*)"', body)) for owner, body in recs if owner.rstrip(".").lower() == name.lower()]


def _cert(domain, cafile=None):
    ctx = ssl.create_default_context(cafile=cafile)
    with socket.create_connection((domain, 443), timeout=10) as sock, ctx.wrap_socket(sock, server_hostname=domain) as s:
        c = s.getpeercert()
        exp = datetime.strptime(c["notAfter"], "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
        issuer = dict(x[0] for x in c["issuer"]).get("organizationName", "")
        return s.version(), exp.date(), issuer


def _security_txt(domain):
    for path in ("/.well-known/security.txt", "/security.txt"):
        try:
            req = urllib.request.Request(f"https://{domain}{path}", headers={"User-Agent": "grc-assistant-posture-check"})
            with urllib.request.urlopen(req, timeout=10) as r:
                body = r.read(20000).decode("utf-8", "replace")
                if r.status == 200 and "contact:" in body.lower():
                    return path
        except Exception:
            continue
    return None


def check(domain, today=None):
    today = today or date.today()
    res = []

    def add(key, ok, found, advice):
        res.append({"check": key, "result": ok, "found": found, "advice": advice, "controls": CONTROLS[key]})
    spf = [t for t in _txt(domain) if t.lower().startswith("v=spf1")]
    if not spf:
        add("spf", "fail", "", "no_spf")
    elif len(spf) > 1:
        add("spf", "fail", " | ".join(spf), "spf_many")
    else:
        end = spf[0].split()[-1].lower()
        add("spf", "pass" if end in ("-all", "~all") else "warn", spf[0], "ok" if end in ("-all", "~all") else "spf_soft")
    dm = [t for t in _txt("_dmarc." + domain) if t.lower().startswith("v=dmarc1")]
    if not dm:
        add("dmarc", "fail", "", "no_dmarc")
    else:
        pol = (re.search(r"\bp=(\w+)", dm[0], re.I) or [None, "none"])[1].lower()
        add("dmarc", "pass" if pol in ("reject", "quarantine") else "warn", dm[0], "ok" if pol != "none" else "dmarc_none")
    sel = [s for s in DKIM_SELECTORS if any(re.search(r"(?:^|;)\s*p=[A-Za-z0-9+/]{20,}", t) for t in _txt(f"{s}._domainkey.{domain}"))]
    add("dkim", "pass" if sel else "info", ", ".join(sel), "ok" if sel else "dkim_unknown")
    mta = [t for t in _txt("_mta-sts." + domain) if t.lower().startswith("v=stsv1")]
    add("mtasts", "pass" if mta else "info", mta[0] if mta else "", "ok" if mta else "no_mtasts")
    try:
        ver, exp, issuer = _cert(domain)
        days = (exp - today).days
        add("tls", "pass" if ver in ("TLSv1.3", "TLSv1.2") else "fail", ver, "ok" if ver in ("TLSv1.3", "TLSv1.2") else "old_tls")
        add("cert", "pass" if days > 30 else "warn" if days >= 0 else "fail", f"{issuer}, expires {exp} ({days} d)",
            "ok" if days > 30 else "cert_soon" if days >= 0 else "cert_expired")
    except ssl.SSLCertVerificationError as e:
        # Windows may lack an intermediate that browsers fetch on their own: retry with the Mozilla bundle (certifi)
        try:
            import certifi
            ver, exp, issuer = _cert(domain, certifi.where())
            days = (exp - today).days
            add("tls", "pass" if ver in ("TLSv1.3", "TLSv1.2") else "fail", ver, "ok" if ver in ("TLSv1.3", "TLSv1.2") else "old_tls")
            add("cert", "pass" if days > 30 else "warn" if days >= 0 else "fail", f"{issuer}, expires {exp} ({days} d)",
                "ok" if days > 30 else "cert_soon" if days >= 0 else "cert_expired")
        except Exception:
            add("cert", "warn", f"could not verify from this machine ({e.verify_message})", "cert_untrusted")
    except Exception as e:
        add("tls", "fail", f"no HTTPS on port 443 ({type(e).__name__})", "no_https")
    st = _security_txt(domain)
    add("securitytxt", "pass" if st else "info", st or "", "ok" if st else "no_securitytxt")
    return res


ADVICE = {
    "en": {"ok": "Good.", "no_spf": "Publish an SPF record listing the servers allowed to send your email, ending with -all or ~all.",
           "spf_many": "Keep a single SPF record: two make SPF fail.", "spf_soft": "End SPF with -all or ~all so other servers cannot send as you.",
           "no_dmarc": "Publish DMARC (start with p=none and reports, then move to quarantine or reject).",
           "dmarc_none": "DMARC only monitors (p=none): move to quarantine, then reject, once reports are clean.",
           "dkim_unknown": "No DKIM key on common names: ask the email provider which selector is used, then check it.",
           "no_mtasts": "Optional: MTA-STS forces encrypted delivery of incoming email.", "old_tls": "Turn off TLS 1.0 and 1.1 on the website.",
           "cert_soon": "Certificate expires within 30 days: renew it (automatic renewal is best).", "cert_expired": "Certificate has expired: renew it now.", "cert_untrusted": "Browsers do not trust the certificate: check the chain and the name it covers.",
           "no_https": "The website does not answer over HTTPS.", "no_securitytxt": "Optional: publish /.well-known/security.txt so researchers know where to report flaws."},
    "fr": {"ok": "Correct.", "no_spf": "Publier un enregistrement SPF listant les serveurs autorisés à envoyer vos e-mails, terminé par -all ou ~all.",
           "spf_many": "Garder un seul enregistrement SPF : deux font échouer SPF.", "spf_soft": "Terminer SPF par -all ou ~all pour qu'aucun autre serveur n'envoie en votre nom.",
           "no_dmarc": "Publier DMARC (commencer par p=none avec rapports, puis passer à quarantine ou reject).",
           "dmarc_none": "DMARC ne fait que surveiller (p=none) : passer à quarantine puis reject quand les rapports sont propres.",
           "dkim_unknown": "Pas de clé DKIM sur les noms courants : demander le sélecteur au fournisseur de messagerie, puis vérifier.",
           "no_mtasts": "Facultatif : MTA-STS impose le chiffrement des e-mails reçus.", "old_tls": "Désactiver TLS 1.0 et 1.1 sur le site.",
           "cert_soon": "Le certificat expire dans moins de 30 jours : le renouveler (idéalement automatiquement).", "cert_expired": "Le certificat a expiré : le renouveler maintenant.", "cert_untrusted": "Les navigateurs ne font pas confiance au certificat : vérifier la chaîne et le nom couvert.",
           "no_https": "Le site ne répond pas en HTTPS.", "no_securitytxt": "Facultatif : publier /.well-known/security.txt pour indiquer où signaler une faille."},
}
NAMES = {"spf": "SPF", "dmarc": "DMARC", "dkim": "DKIM", "mtasts": "MTA-STS", "tls": "TLS", "cert": "Certificate", "securitytxt": "security.txt"}


def run(ws, domain=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    if not domain:
        return "Usage: assistant.py domain <client> <domain>"
    domain = domain.lower().strip().rstrip(".")
    auth = {a["domain"].lower(): a for a in ws.meta.get("authorised_domains", [])}
    if domain not in auth:
        return (f"{domain} n'est pas autorisé pour {ws.name}. Ajoutez-le à workspace.json sous \"authorised_domains\" avec la référence de l'autorisation écrite du client."
                if fr else f"{domain} is not authorised for {ws.name}. Add it to workspace.json under \"authorised_domains\" with the reference of the client's written authorisation.")
    today = date.today()
    res = check(domain, today)
    (ws.dir / "checks").mkdir(exist_ok=True)
    js = ws.dir / "checks" / f"domain_{domain}_{today}.json"
    js.write_text(json.dumps({"domain": domain, "date": today.isoformat(), "authorisation": auth[domain].get("ref", ""), "results": res},
                             indent=2, ensure_ascii=False), encoding="utf-8")
    word = {"pass": "OK", "warn": "À revoir" if fr else "Review", "fail": "À corriger" if fr else "Fix", "info": "Info"}
    md = [f"# {'Contrôle e-mail et domaine' if fr else 'Email and domain check'}{' :' if fr else ':'} {domain}", "",
          (f"_{ws.name} · {today} · lecture seule des enregistrements publics · autorisation : {auth[domain].get('ref', '-')}_" if fr else
           f"_{ws.name} · {today} · read-only, public records · authorisation: {auth[domain].get('ref', '-')}_"), "",
          f"| {'Contrôle' if fr else 'Check'} | {'Résultat' if fr else 'Result'} | {'Constaté' if fr else 'Found'} | {'Que faire' if fr else 'What to do'} | ISO 27001 |",
          "|---|---|---|---|---|"]
    for r in res:
        md.append(f"| {('Certificat' if fr and r['check'] == 'cert' else NAMES[r['check']])} | {word[r['result']]} | `{r['found'] or '-'}` | {ADVICE[lang][r['advice']]} | {', '.join(r['controls'])} |")
    md += ["", ("Preuve datée pour le registre : " if fr else "Dated proof for the register: ") + f"`checks/{js.name}`. " +
           ("À refaire tous les 3 mois ou après un changement de messagerie." if fr else "Repeat every 3 months or after an email change.")]
    out = ws.output / f"domain_{domain}_{today}{gap._sfx(lang)}.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    bad = [NAMES[r["check"]] for r in res if r["result"] in ("fail", "warn")]
    return (f"{ws.label}: {domain} " + (f"{len(bad)} point(s) à traiter : {', '.join(bad)}" if fr and bad else "conforme" if fr else
                                       f"{len(bad)} to fix or review: {', '.join(bad)}" if bad else "all good") + f". Written: output/{out.name}")
