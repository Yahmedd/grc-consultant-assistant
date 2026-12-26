"""ISMS document pack, built from the client's intake, register and gap status (ISO 27001 clauses 4 to 10).

Writes output/isms/ (EN) or output/isms/*_fr (FR):
  01 scope, 02 context and interested parties, 03 risk method, 04 risk register and treatment plan,
  05 security objectives, 06 training and awareness plan, 07 internal audit programme,
  08 management review (prefilled), 09 corrective action log, 00 document register,
  plus isms_registers(_fr).xlsx with every register as a sheet (drop-downs for status and treatment).
All wording is mine. Drafts for the consultant to review with the client, never a copy of the standard.
"""
import csv
import re
import json
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from . import docmeta, gap
from .intake import tr
from . import safecells

KNOW = Path(__file__).resolve().parent.parent / "knowledge"

# id, threat EN, threat FR, asset EN, asset FR, condition on answers, likelihood, impact, linked Annex A controls
RISKS = [
    ("R01", "Ransomware stops the core services", "Un rançongiciel arrête les services principaux",
     "hosting", "always", 3, 4, ["A.8.7", "A.8.13", "A.5.30"]),
    ("R02", "Phishing leads to a stolen staff account", "Un hameçonnage permet de voler un compte salarié",
     "email,staff", "always", 3, 3, ["A.6.3", "A.8.5", "A.5.17"]),
    ("R03", "Card data stolen from payment systems", "Vol de données de cartes dans les systèmes de paiement",
     "card", "card_data", 2, 4, ["A.8.24", "A.8.12", "A.8.16"]),
    ("R04", "Personal data of clients or staff exposed", "Exposition de données personnelles de clients ou salariés",
     "customer,hr", "personal_data", 2, 4, ["A.5.34", "A.8.11", "A.5.12"]),
    ("R05", "Cloud setting error makes data public", "Une erreur de configuration cloud rend des données publiques",
     "each:hosting", "hosting", 3, 3, ["A.5.23", "A.8.9", "A.8.32"]),
    ("R06", "A key supplier fails or is breached", "Un fournisseur clé tombe en panne ou est piraté",
     "each:supplier", "key_suppliers", 2, 3, ["A.5.19", "A.5.21", "A.5.22"]),
    ("R07", "Staff keep more access than they need", "Des salariés gardent plus d'accès que nécessaire",
     "email,hosting", "always", 2, 3, ["A.5.15", "A.5.18", "A.8.2"]),
    ("R08", "A known flaw is exploited before it is patched", "Une faille connue est exploitée avant d'être corrigée",
     "hosting,devices", "always", 3, 3, ["A.8.8", "A.8.19"]),
    ("R09", "Service down for hours with no working restore", "Service arrêté des heures sans restauration fonctionnelle",
     "hosting", "always", 2, 4, ["A.8.13", "A.8.14", "A.5.29"]),
    ("R10", "A legal notification deadline is missed", "Un délai légal de notification est dépassé",
     "customer,hr", "law", 2, 3, ["A.5.24", "A.5.26", "A.5.31"]),
    ("R11", "Confidential data pasted into AI tools", "Des données confidentielles copiées dans des outils d'IA",
     "ai", "ai", 3, 2, ["A.5.10", "A.5.12", "A.6.3"]),
    ("R12", "A flaw in our product reaches customers", "Une faille de notre produit arrive chez les clients",
     "product", "digital_products", 2, 3, ["A.8.25", "A.8.28", "A.8.29"]),
    ("R13", "A laptop is lost or stolen", "Un ordinateur portable est perdu ou volé",
     "devices", "always", 2, 2, ["A.8.1", "A.7.9", "A.8.24"]),
]


ASSET_COLS = ["id", "key", "name", "type", "owner", "confidentiality", "integrity", "availability", "notes"]


def _draft_assets(ans, lead, fr):
    t = lambda en, f_: f_ if fr else en
    rows = []

    def add(key, name, typ, c, i, a, notes=""):
        rows.append({"id": f"AS-{len(rows) + 1:02d}", "key": key, "name": name, "type": typ, "owner": lead,
                     "confidentiality": c, "integrity": i, "availability": a, "notes": notes})
    if ans.get("personal_data") == "yes":
        add("customer", t("Customer data", "Données clients"), t("Information", "Information"), 3, 3, 2)
        add("hr", t("Staff and HR data", "Données salariés et RH"), t("Information", "Information"), 3, 2, 1)
    if ans.get("card_data") == "yes":
        add("card", t("Card data", "Données de cartes"), t("Information", "Information"), 3, 3, 2, "PCI DSS")
    for h in [x.strip() for x in (ans.get("hosting") or "").split(",") if x.strip()]:
        add("hosting", t(f"Hosting: {h}", f"Hébergement : {h}"), t("System", "Système"), 3, 3, 3)
    add("email", t("Email and collaboration tools", "Messagerie et outils collaboratifs"), t("System", "Système"), 2, 2, 2)
    add("devices", t("Laptops and phones", "Ordinateurs portables et téléphones"), t("Device", "Équipement"), 2, 1, 1)
    if ans.get("digital_products") == "yes" or ans.get("sector") == "software":
        add("product", t("Source code and product", "Code source et produit"), t("System", "Système"), 3, 3, 2)
    if ans.get("ai", "none") not in ("none", ""):
        add("ai", t("AI tools in use", "Outils d'IA utilisés"), t("System", "Système"), 2, 2, 1)
    for sp in [x.strip() for x in (ans.get("key_suppliers") or "").split(",") if x.strip()]:
        add("supplier", sp, t("Supplier", "Fournisseur"), 2, 2, 2)
    add("staff", t("Staff and their know-how", "Salariés et savoir-faire"), t("People", "Personnes"), 2, 1, 2)
    return rows


def _assets(ws, ans, leads, fr):
    """Client's asset inventory: workspaces/<client>/assets.csv. A first draft is written from the intake (in English);
    edit it, then re-run. Default names and roles still untouched are shown in French in French documents."""
    p = ws.dir / "assets.csv"
    drafted = not p.exists()
    if drafted:
        with p.open("w", encoding="utf-8", newline="") as f:
            w = safecells.DictWriter(f, fieldnames=ASSET_COLS)
            w.writeheader()
            w.writerows(_draft_assets(ans, leads[0], False))
    with p.open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if fr:
        en = {r["id"]: r for r in _draft_assets(ans, leads[0], False)}
        fr_ = {r["id"]: r for r in _draft_assets(ans, leads[1], True)}
        for r in rows:
            d = en.get(r["id"])
            if d:
                for k in ("name", "type", "owner"):
                    if r[k] == d[k]:
                        r[k] = fr_[r["id"]][k]
    return rows, drafted


def _cond(c, ans, keys):
    if c == "always":
        return True
    if c == "law":
        return bool(keys & {"gdpr", "nis2", "dora", "cra", "aiact", "ukgdpr"})
    if c == "ai":
        return ans.get("ai", "none") not in ("none", "")
    if c in ("hosting", "key_suppliers"):
        return bool((ans.get(c) or "").strip())
    return ans.get(c) == "yes"


def _level(score, fr):
    if score >= 12:
        return "Critique" if fr else "Critical"
    if score >= 8:
        return "Élevé" if fr else "High"
    if score >= 4:
        return "Moyen" if fr else "Medium"
    return "Faible" if fr else "Low"


def _register(ws):
    p = ws.dir / "register.csv"
    if not p.exists():
        return {}
    with p.open(encoding="utf-8-sig") as f:
        return {r["id"]: r for r in csv.DictReader(f) if r["framework"] == "ISO 27001"}


def _titles(fr=False):
    """Control titles in my own words: the requirements catalog (EN/FR, all 93 controls), then annex_a_titles.csv."""
    with (KNOW / "annex_a_titles.csv").open(encoding="utf-8-sig") as f:
        out = {r["annex_a_control"]: r["title"] for r in csv.DictReader(f)}
    with (KNOW / "iso27001_requirements.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            txt = r.get("requirement_fr") if fr else r.get("requirement")
            if r["id"].startswith("A.") and txt and (fr or r["id"] not in out):
                out[r["id"]] = txt
    return out


def _md_table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows]
    return out


def build(ws, day, lang):
    fr = lang == "fr"
    t = lambda en, f: f if fr else en
    prof = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8"))
    ans, keys = prof["answers"], {a["key"] for a in prof["applies"]}
    name = ws.name
    lead = t("Security Officer", "Responsable sécurité") if ans.get("security_lead") == "yes" else t("CEO (acting security lead)", "Dirigeant (sécurité par intérim)")
    reg, titles = _register(ws), _titles(fr)
    ctl = lambda c: titles.get(c) or (reg.get(c) or {}).get("requirement", c)
    suppliers = [s.strip() for s in (ans.get("key_suppliers") or "").split(",") if s.strip()]
    applies = [(tr(a["name"], lang), a["type"], tr(a.get("regulator") or "", lang)) for a in prof["applies"]]
    kind = {"law": t("Law", "Loi"), "contract": t("Customers / contract", "Clients / contrat"), "chosen": t("Chosen", "Choisi")}
    target = ans.get("target_date") or ""
    docs = {}

    # 01 scope
    docs["01_scope"] = (t("ISMS scope", "Périmètre du SMSI"), "4.3", [
        t(f"**Organisation:** {name}. **Activity:** {ans.get('sector', '')}. **People:** {ans.get('employees', '').replace('_', ' to ')}.",
          f"**Organisation :** {name}. **Activité :** {ans.get('sector', '')}. **Effectif :** {ans.get('employees', '').replace('_', ' à ')}."),
        "",
        t("**In scope:** the people, processes, systems and locations used to design, run and support the services the company sells, "
          "including the hosting below and the suppliers that touch client data.",
          "**Dans le périmètre :** les personnes, processus, systèmes et sites utilisés pour concevoir, exploiter et assurer le support des services "
          "vendus, y compris l'hébergement ci-dessous et les fournisseurs qui touchent aux données clients."),
        "",
        t("**Hosting:** ", "**Hébergement :** ") + (ans.get("hosting") or t("[TO COMPLETE: where systems and data are hosted]", "[À COMPLÉTER : où sont hébergés les systèmes et les données]")),
        t("**Key suppliers (interfaces):** ", "**Fournisseurs clés (interfaces) :** ") + (", ".join(suppliers) or t("none listed", "aucun indiqué")),
        t("**Languages of work:** ", "**Langues de travail :** ") + (ans.get("languages") or "-"),
        "",
        t("**Why now:** ", "**Pourquoi maintenant :** ") + (ans.get("driver") or "-"),
        "",
        t("**Out of scope:** [TO COMPLETE: anything left out (a site, a subsidiary, a legacy system) and why. Management decides; an exclusion must not weaken the services above.]",
          "**Hors périmètre :** [À COMPLÉTER : ce qui est exclu (un site, une filiale, un ancien système) et pourquoi. La direction décide ; une exclusion ne doit pas affaiblir les services ci-dessus.]"),
        t("**Sites and teams:** [TO COMPLETE: offices, remote work, teams and who leads them]",
          "**Sites et équipes :** [À COMPLÉTER : bureaux, télétravail, équipes et leurs responsables]"),
    ])

    # 02 context and interested parties
    parties = [(t("Management board", "Direction"), t("Security that supports growth, no surprises", "Une sécurité qui soutient la croissance, sans surprise"), t("Internal", "Interne")),
               (t("Staff", "Salariés"), t("Clear rules, tools that work, training", "Des règles claires, des outils qui marchent, de la formation"), t("Internal", "Interne")),
               (t("Clients", "Clients"), t("Their data protected, service available, proof on request", "Données protégées, service disponible, preuves sur demande"), t("External", "Externe"))]
    for n, typ, regl in applies:
        if typ == "law" and regl:
            parties.append((regl, t(f"Compliance with {n}, notifications on time", f"Conformité à {n}, notifications dans les délais"), t("Regulator", "Autorité")))
        elif typ == "contract":
            parties.append((regl or t("Customers", "Clients"), t(f"{n} met and proven", f"{n} respecté et prouvé"), t("Contract", "Contrat")))
    for s in suppliers:
        parties.append((s, t("Clear security clauses, incident contact", "Clauses de sécurité claires, contact incident"), t("Supplier", "Fournisseur")))
    parties.append((t("Insurer", "Assureur"), t("Basic controls in place, incidents declared quickly", "Mesures de base en place, incidents déclarés vite"), t("External", "Externe")))
    issues_int = [t(f"Security lead: {'in place' if ans.get('security_lead') == 'yes' else 'not yet named'}", f"Responsable sécurité : {'en place' if ans.get('security_lead') == 'yes' else 'pas encore nommé'}"),
                  t(f"Current certifications: {ans.get('certifications') or 'none'}", f"Certifications actuelles : {ans.get('certifications') or 'aucune'}"),
                  t(f"Use of AI: {ans.get('ai', 'none')}", f"Usage de l'IA : {ans.get('ai', 'none')}")]
    issues_ext = [f"{n} ({kind[typ]})" for n, typ, _ in applies]
    docs["02_context"] = (t("Context and interested parties", "Contexte et parties intéressées"), "4.1, 4.2", [
        "## " + t("Internal issues", "Enjeux internes"), *[f"- {x}" for x in issues_int], "",
        "## " + t("External issues", "Enjeux externes"), *[f"- {x}" for x in issues_ext], "",
        "## " + t("Interested parties", "Parties intéressées"),
        *_md_table([t("Party", "Partie"), t("What they expect", "Ce qu'elle attend"), t("Type", "Type")], parties)])

    # 03 risk method
    docs["03_risk_method"] = (t("Risk assessment method", "Méthode d'appréciation des risques"), "6.1.2", [
        t("Each risk links a threat to an asset. It is scored for likelihood and impact on a scale of 1 to 4, before and after the controls in place.",
          "Chaque risque relie une menace à un actif. Il est noté en vraisemblance et en impact de 1 à 4, avant et après les mesures en place."), "",
        *_md_table([t("Score", "Note"), t("Likelihood", "Vraisemblance"), t("Impact", "Impact")],
                   [(1, t("Unlikely: not seen in 5 years", "Peu probable : pas vu en 5 ans"), t("Minor: no client effect", "Mineur : sans effet client")),
                    (2, t("Possible: seen in the sector", "Possible : déjà vu dans le secteur"), t("Significant: some clients, hours", "Significatif : quelques clients, quelques heures")),
                    (3, t("Likely: expected within a year", "Probable : attendu dans l'année"), t("Serious: many clients, a regulator informed", "Grave : beaucoup de clients, autorité informée")),
                    (4, t("Almost certain: already happening", "Quasi certain : déjà en cours"), t("Critical: service stopped, fines, lost contracts", "Critique : service arrêté, amendes, contrats perdus"))]), "",
        t("**Level = likelihood × impact:** 12 to 16 critical, 8 to 11 high, 4 to 7 medium, 1 to 3 low.",
          "**Niveau = vraisemblance × impact :** 12 à 16 critique, 8 à 11 élevé, 4 à 7 moyen, 1 à 3 faible."),
        t("**Acceptance:** low and medium residual risks can be accepted by the risk owner. High and critical residual risks need a treatment plan, or written acceptance by management.",
          "**Acceptation :** les risques résiduels faibles et moyens peuvent être acceptés par leur propriétaire. Les risques élevés et critiques demandent un plan de traitement ou une acceptation écrite de la direction."),
        t("**Risk appetite:** low for client data, payments and legal obligations; moderate for internal tools and new projects. Management confirms it each year in the management review.",
          "**Appétence au risque :** faible pour les données clients, les paiements et les obligations légales ; modérée pour les outils internes et les nouveaux projets. La direction la confirme chaque année en revue de direction."),
        t("**Treatments:** reduce (add controls), avoid (stop the activity), share (insurance, contract), accept.",
          "**Traitements :** réduire (ajouter des mesures), éviter (arrêter l'activité), partager (assurance, contrat), accepter."),
        t(f"**Review:** every year, and after any major incident or change. **Owner of the method:** {lead}.",
          f"**Revue :** chaque année, et après tout incident ou changement majeur. **Propriétaire de la méthode :** {lead}.")])

    # 04 risk register: residual likelihood drops with the share of linked controls already proven
    leads = ("Security Officer", "Responsable sécurité") if ans.get("security_lead") == "yes" else ("CEO (acting security lead)", "Dirigeant (sécurité par intérim)")
    assets, drafted = _assets(ws, ans, leads, fr)
    # threat watch (public alerts on the client's products, last 30 days) raises the likelihood of the matching risks
    from . import watch
    w = watch.latest(ws, day)
    exploited = [f for f in (w or {}).get("found", []) if f["exploited"]]
    # imported vulnerability scan: exploited flaws actually found on the client's hosts weigh more than an alert
    from . import vulnscan
    sc = vulnscan.latest(ws, day)
    on_hosts = [v for v in (sc or {}).get("findings", []) if v["exploited"]]
    bump = {"R08": 2 if on_hosts else 1 if exploited else 0,
            "R01": 1 if any(f["ransomware"] for f in exploited + on_hosts) else 0}
    risks = []
    for rid, ten, tfr, sel, cond, l, i, cs in RISKS:
        if not _cond(cond, ans, keys):
            continue
        each = sel.startswith("each:")
        want = set(sel.replace("each:", "").split(","))
        linked = [a for a in assets if a["key"] in want]
        if not linked:
            continue
        if bump.get(rid):
            l = min(4, l + bump[rid])
        groups = [[a] for a in linked] if each else [linked]
        for n, grp in enumerate(groups, 1):
            # impact follows the most critical linked asset (C/I/A 1-3 maps to impact 2-4), never below the template
            crit = max(max(int(a.get(k) or 1) for k in ("confidentiality", "integrity", "availability")) for a in grp)
            ii = max(i, min(4, crit + 1)) if crit >= 3 else i
            st = [(reg.get(c) or {}).get("status", "not started") for c in cs]
            done = sum(1 if x == "evidenced" else 0.5 if x == "implemented" else 0 for x in st) / len(cs)  # no proof yet = half
            rl = max(1, l - round(2 * done))
            missing = [c for c, x in zip(cs, st) if x != "evidenced"]
            owner = grp[0].get("owner") or lead
            treat = t("Reduce", "Réduire") if (missing and rl * ii >= 4) or rl * ii >= 8 else t("Accept", "Accepter")
            plan = "; ".join(c if ctl(c) == c else f"{c} {ctl(c)}" for c in missing)
            if bump.get(rid):
                plan = (t("Fix the exploited flaws found by the scan (output/scan_*.md)", "Corriger les failles exploitées trouvées par le scan (output/scan_*.md)") if on_hosts and rid == "R08"
                        else t("Apply the fixes listed in the threat watch", "Appliquer les correctifs listés par la veille menaces")) + ("; " + plan if plan else "")
            elif not plan and rl * ii >= 8:
                plan = t("Controls proven but the risk stays high: add a measure or have management accept it",
                         "Mesures prouvées mais le risque reste élevé : ajouter une mesure ou le faire accepter par la direction")
            plan = plan or t("Controls in place, keep monitoring", "Mesures en place, poursuivre le suivi")
            rid2 = f"{rid}-{n}" if each and len(groups) > 1 else rid
            risks.append([rid2, tfr if fr else ten, "; ".join(f"{a['id']} {a['name']}" for a in grp), l, ii, l * ii, _level(l * ii, fr), ", ".join(cs),
                          rl, ii, rl * ii, _level(rl * ii, fr), treat, plan, owner, (day + timedelta(days=90 if missing else 365)).isoformat(), "", ""])
    rhead = [t("ID", "ID"), t("Threat", "Menace"), t("Asset", "Actif"), "L", "I", t("Score", "Note"), t("Level", "Niveau"),
             t("Controls", "Mesures"), t("Residual L", "V résiduelle"), t("Residual I", "I résiduel"), t("Residual score", "Note résiduelle"),
             t("Residual level", "Niveau résiduel"), t("Treatment", "Traitement"), t("Action", "Action"), t("Owner", "Propriétaire"), t("Next review", "Prochaine revue"),
             t("Accepted by (name, role)", "Accepté par (nom, fonction)"), t("Acceptance date", "Date d'acceptation")]
    high = [r for r in risks if r[10] >= 8]
    ahd = [t("ID", "ID"), t("Asset", "Actif"), t("Type", "Type"), t("Owner", "Propriétaire"), "C", "I", t("A", "D")]
    docs["04_risk_register"] = (t("Risk register and treatment plan", "Registre des risques et plan de traitement"), "6.1.2, 6.1.3, 8.2, 8.3", [
        *([t(f"Threat watch of {w['date']}: {len(exploited)} flaw(s) actively exploited in products this client uses, so the likelihood of R08"
             + (" and R01 (ransomware)" if bump['R01'] else "") + " is raised by one level. See output/watch_*.md.",
             f"Veille menaces du {w['date']} : {len(exploited)} faille(s) activement exploitée(s) dans des produits utilisés par le client ; la vraisemblance de R08"
             + (" et R01 (rançongiciel)" if bump['R01'] else "") + " est relevée d'un niveau. Voir output/watch_*.md."), ""] if exploited and not on_hosts else []),
        *([t(f"Vulnerability scan of {sc['date']}: {len(on_hosts)} flaw(s) that attackers use now were found on the client's own hosts, so the likelihood of R08 is raised by two levels"
             + (" and R01 (ransomware) by one" if bump['R01'] else "") + ". See output/scan_*.md.",
             f"Scan de vulnérabilités du {sc['date']} : {len(on_hosts)} faille(s) exploitée(s) en ce moment trouvée(s) sur les hôtes du client ; la vraisemblance de R08 est relevée de deux niveaux"
             + (" et celle de R01 (rançongiciel) d'un niveau" if bump['R01'] else "") + ". Voir output/scan_*.md."), ""] if on_hosts else []),
        t(f"{len(risks)} risks for this profile. {len(high)} {'stays' if len(high) == 1 else 'stay'} high or critical after current controls.",
          f"{len(risks)} risques pour ce profil. {len(high)} {'reste élevé ou critique' if len(high) < 2 else 'restent élevés ou critiques'} après les mesures actuelles."), "",
        *_md_table([rhead[0], rhead[1], rhead[2], t("Before", "Avant"), t("After", "Après"), rhead[12], rhead[13], rhead[14]],
                   [[r[0], r[1], r[2], f"{r[5]} {r[6]}", f"{r[10]} {r[11]}", r[12], r[13], r[14]] for r in risks]), "",
        t("The draft Statement of Applicability from the gap analysis lists every Annex A control; this register shows why each one matters here.",
          "Le projet de déclaration d'applicabilité issu de l'analyse d'écarts liste chaque mesure de l'annexe A ; ce registre montre pourquoi chacune compte ici."), "",
        "## " + t("Assets", "Actifs"),
        t("From workspaces/<client>/assets.csv. " + ("First draft written from the intake: check it with the client, then re-run. " if drafted else "") +
          "Criticality 1 to 3 for confidentiality, integrity, availability; the highest one raises the impact of the linked risks.",
          "Issu de workspaces/<client>/assets.csv. " + ("Premier projet écrit à partir du cadrage : à vérifier avec le client, puis relancer. " if drafted else "") +
          "Criticité de 1 à 3 en confidentialité, intégrité, disponibilité ; la plus haute augmente l'impact des risques liés."), "",
        *_md_table(ahd, [[a["id"], a["name"], a["type"], a["owner"], a["confidentiality"], a["integrity"], a["availability"]] for a in assets]), "",
        "## " + t("Approval of the treatment plan", "Approbation du plan de traitement"),
        t("Management approves the plan and the resources it needs. Without this signature the register is a draft.",
          "La direction approuve le plan et les moyens nécessaires. Sans cette signature, le registre reste un projet."), "",
        *_md_table([t("Name", "Nom"), t("Role", "Fonction"), t("Date", "Date"), t("Signature", "Signature")], [["", t("CEO / management", "Direction générale"), "", ""], ["", lead, "", ""]]), "",
        "## " + t("Acceptance of residual risks", "Acceptation des risques résiduels"),
        t("Each residual risk is accepted by its owner. High or critical residual risks are accepted by management only, in writing.",
          "Chaque risque résiduel est accepté par son propriétaire. Les risques résiduels élevés ou critiques ne sont acceptés que par la direction, par écrit."), "",
        *_md_table([rhead[0], rhead[11], t("Who must accept", "Qui doit accepter"), t("Name", "Nom"), t("Date", "Date"), t("Signature", "Signature")],
                   [[r[0], r[11], t("Management", "Direction") if r[10] >= 8 else r[14], "", "", ""] for r in risks]), "",
        "## " + t("Versions", "Versions"),
        *_md_table([t("Version", "Version"), t("Date", "Date"), t("Change", "Modification"), t("By", "Par")],
                   [["0.1", day.isoformat(), t("First draft from the assistant", "Premier projet issu de l'assistant"), lead], ["1.0", "", t("Approved by management", "Approuvé par la direction"), ""]])])

    # 05 objectives, measured from today's figures
    iso = [r for r in reg.values() if r["status"] not in ("not applicable", "n/a")]
    ready = round(100 * sum(r["status"] == "evidenced" for r in iso) / len(iso), 1) if iso else 0
    by = target or (day + timedelta(days=365)).strftime("%Y-%m")
    obj = []
    if ans.get("goal") == "iso27001" or "iso27001" in keys:
        obj.append((t("Be ready for ISO 27001 certification", "Être prêt pour la certification ISO 27001"),
                    t("Share of applicable requirements with evidence", "Part des exigences applicables prouvées"), f"{ready} %", "100 %", by))
    obj += [(t("Train every employee", "Former chaque salarié"), t("Staff who finished the yearly training", "Salariés ayant suivi la formation annuelle"), "-", "100 %", by),
            (t("Resist phishing", "Résister à l'hameçonnage"), t("Click rate in phishing tests", "Taux de clic aux tests d'hameçonnage"), "-", "< 5 %", by),
            (t("Patch fast", "Corriger vite"), t("Critical patches applied within 14 days", "Correctifs critiques appliqués sous 14 jours"), "-", "95 %", by),
            (t("Prove backups work", "Prouver que les sauvegardes marchent"), t("Restore tests passed per quarter", "Tests de restauration réussis par trimestre"), "-", "1 / " + t("quarter", "trimestre"), by)]
    if keys & {"gdpr", "nis2", "dora", "cra"}:
        obj.append((t("Notify on time", "Notifier dans les délais"), t("Notifiable incidents reported within the legal deadline", "Incidents notifiables déclarés dans le délai légal"), "-", "100 %", by))
    if suppliers:
        obj.append((t("Know our suppliers", "Maîtriser nos fournisseurs"), t("Key suppliers reviewed this year", "Fournisseurs clés revus cette année"), "-", f"{len(suppliers)} / {len(suppliers)}", by))
    if ans.get("ai", "none") not in ("none", ""):
        obj.append((t("Use AI safely", "Utiliser l'IA sans risque"), t("Staff trained on AI use (AI Act Art. 4)", "Salariés formés à l'usage de l'IA (RIA art. 4)"), "-", "100 %", by))
    ohead = [t("Objective", "Objectif"), t("Measure", "Indicateur"), t("Today", "Aujourd'hui"), t("Target", "Cible"), t("By", "Échéance")]
    docs["05_objectives"] = (t("Security objectives", "Objectifs de sécurité"), "6.2", [
        t(f"Each objective has a number, an owner ({lead} unless stated) and a date. Results go to the management review.",
          f"Chaque objectif a un chiffre, un responsable ({lead} sauf mention) et une date. Les résultats vont en revue de direction."), "",
        *_md_table(ohead, obj)])

    # 06 training and awareness
    tr_rows = [(t("All staff", "Tous les salariés"), t("Security basics, reporting an incident, phishing", "Bases de sécurité, signaler un incident, hameçonnage"), t("At hiring, then yearly", "À l'arrivée, puis chaque année")),
               (t("All staff", "Tous les salariés"), t("Phishing test", "Test d'hameçonnage"), t("Every quarter", "Chaque trimestre")),
               (t("Admins and IT", "Administrateurs et IT"), t("Privileged access, logging, incident handling", "Accès à privilèges, journalisation, gestion d'incident"), t("Yearly", "Chaque année")),
               (t("Management", "Direction"), t("ISMS roles, risk decisions, incident escalation", "Rôles SMSI, décisions de risque, escalade d'incident"), t("Yearly", "Chaque année"))]
    if "dora" in keys:
        tr_rows.append((t("Management body", "Organe de direction"), t("ICT risk under DORA (Art. 5)", "Risque informatique selon DORA (art. 5)"), t("Yearly", "Chaque année")))
    if ans.get("personal_data") == "yes":
        tr_rows.append((t("Teams handling personal data", "Équipes traitant des données personnelles"), t("GDPR basics, spotting and reporting a breach", "Bases RGPD, repérer et signaler une violation"), t("Yearly", "Chaque année")))
    if ans.get("card_data") == "yes":
        tr_rows.append((t("Staff near card data", "Salariés proches des données de cartes"), t("PCI DSS card data handling", "Manipulation des données de cartes PCI DSS"), t("Yearly", "Chaque année")))
    if ans.get("digital_products") == "yes" or ans.get("sector") == "software":
        tr_rows.append((t("Developers", "Développeurs"), t("Secure coding, secrets, dependency risks", "Code sécurisé, secrets, risques des dépendances"), t("Yearly", "Chaque année")))
    if ans.get("ai", "none") not in ("none", ""):
        tr_rows.append((t("Staff using AI tools", "Salariés utilisant l'IA"), t("AI literacy: what not to paste, checking outputs", "Culture IA : quoi ne pas copier, vérifier les résultats"), t("At hiring, then yearly", "À l'arrivée, puis chaque année")))
    thead = [t("Who", "Qui"), t("Training", "Formation"), t("When", "Quand")]
    docs["06_training"] = (t("Training and awareness plan", "Plan de formation et de sensibilisation"), "7.2, 7.3", [
        t("Keep the attendance list and test results: auditors ask for them.", "Conservez les feuilles de présence et les résultats : les auditeurs les demandent."), "",
        *_md_table(thead, tr_rows)])

    # 07 internal audit programme over 12 months
    themes = [(t("Clauses 4 to 6: scope, leadership, risk", "Clauses 4 à 6 : périmètre, leadership, risques"), "A.5.1-A.5.8"),
              (t("Organisational controls and suppliers", "Mesures organisationnelles et fournisseurs"), "A.5.9-A.5.37"),
              (t("People and physical controls", "Mesures liées aux personnes et physiques"), "A.6, A.7"),
              (t("Technical controls", "Mesures technologiques"), "A.8"),
              (t("Clauses 7 to 10: support, operation, review, improvement", "Clauses 7 à 10 : support, fonctionnement, revue, amélioration"), "-")]
    audits, start = [], date(day.year, day.month, 1)
    cert = bool(target and ans.get("goal") == "iso27001")
    if cert:  # before certification: one full audit; themed audits then cover the first surveillance year
        y, mo = map(int, target.split("-"))
        start = date(y, mo, 1)
    for n, (theme, ctrls) in enumerate(themes):
        m = start.month - 1 + 2 + n * 2
        when = date(start.year + m // 12, m % 12 + 1, 15)
        audits.append([f"IA-{n + 1:02d}", when.isoformat(), theme, ctrls, t("Independent auditor (not auditing own work)", "Auditeur indépendant (n'audite pas son propre travail)"), t("Planned", "Prévu")])
    if cert:
        m = y * 12 + mo - 1 - 2
        audits.append(["IA-FULL", date(m // 12, m % 12 + 1, 1).isoformat(), t("Full internal audit before the certification audit", "Audit interne complet avant l'audit de certification"),
                       t("All", "Toutes"), t("External auditor", "Auditeur externe"), t("Planned", "Prévu")])
        audits.sort(key=lambda a: a[1])
    ahead = [t("ID", "ID"), t("Date", "Date"), t("Theme", "Thème"), t("Controls", "Mesures"), t("Auditor", "Auditeur"), t("Status", "Statut")]
    docs["07_audit_programme"] = (t("Internal audit programme", "Programme d'audit interne"), "9.2", [
        t("Every part of the ISMS is audited at least once a year. Findings go to the corrective action log.",
          "Chaque partie du SMSI est auditée au moins une fois par an. Les constats vont dans le registre des actions correctives."), "",
        *_md_table(ahead, audits)])

    # 08 management review, prefilled with today's figures
    p1 = [r for r in reg.values() if r["status"] not in ("evidenced", "not applicable", "n/a")]
    cal = []
    try:
        from . import calendar_
        cal = [e for e in calendar_.events(ws, lang) if e["date"] >= day.isoformat()][:4]
    except Exception:
        pass
    docs["08_management_review"] = (t("Management review", "Revue de direction"), "9.3", [
        t(f"**Date:** [TO COMPLETE: date of the meeting] · **Chair:** management · **Prepared by:** {lead} · **Figures as of {day}**",
          f"**Date :** [À COMPLÉTER : date de la réunion] · **Présidence :** direction · **Préparée par :** {lead} · **Chiffres au {day}**"), "",
        "## " + t("1. Actions from the last review", "1. Actions de la revue précédente"), t("- Status of each: done / late / dropped", "- Statut de chacune : faite / en retard / abandonnée"), "",
        "## " + t("2. What changed around us", "2. Ce qui a changé autour de nous"),
        *([f"- {e['date']}: {e['event']}" for e in cal] or [t("- No dated change ahead", "- Aucun changement daté à venir")]), "",
        "## " + t("3. How security is performing", "3. Performance de la sécurité"),
        t(f"- ISO 27001 requirements with evidence: **{ready} %**", f"- Exigences ISO 27001 prouvées : **{ready} %**"),
        t(f"- Open actions: **{len(p1)}**", f"- Actions ouvertes : **{len(p1)}**"),
        t(f"- Risks still high or critical: **{len(high)}**", f"- Risques encore élevés ou critiques : **{len(high)}**"),
        t("- Incidents and near misses since last review: [TO COMPLETE: how many, which ones were notified, lessons learnt]",
          "- Incidents et quasi-incidents depuis la dernière revue : [À COMPLÉTER : combien, lesquels ont été notifiés, enseignements]"),
        t("- Audit findings and corrective actions: [TO COMPLETE: findings since the last review, how many closed]",
          "- Constats d'audit et actions correctives : [À COMPLÉTER : constats depuis la dernière revue, combien sont clos]"),
        t("- Objectives: see 05, result for each", "- Objectifs : voir 05, résultat pour chacun"), "",
        "## " + t("4. Feedback from clients, regulators and suppliers", "4. Retours des clients, autorités et fournisseurs"),
        t("- [TO COMPLETE: complaints, questionnaire results, regulator letters, supplier incidents]",
          "- [À COMPLÉTER : réclamations, résultats de questionnaires, courriers d'autorités, incidents fournisseurs]"), "",
        "## " + t("5. Decisions", "5. Décisions"),
        t("- Changes to scope, policies or objectives:", "- Changements de périmètre, politiques ou objectifs :"),
        t("- Risks accepted (name and signature):", "- Risques acceptés (nom et signature) :"),
        t("- Budget and people needed:", "- Budget et ressources nécessaires :"),
        t("- Next review date:", "- Date de la prochaine revue :")])

    # 09 corrective actions log (empty, with the columns auditors expect)
    chead = [t("ID", "ID"), t("Date found", "Date du constat"), t("Source (audit, incident, review)", "Source (audit, incident, revue)"), t("What is wrong", "Écart constaté"),
             t("Root cause", "Cause"), t("Correction now", "Correction immédiate"), t("Corrective action", "Action corrective"), t("Owner", "Responsable"),
             t("Due", "Échéance"), t("Status", "Statut"), t("Checked effective on", "Efficacité vérifiée le")]
    docs["09_corrective_actions"] = (t("Nonconformities and corrective actions", "Non-conformités et actions correctives"), "10.2", [
        t("Use the 'Corrective actions' sheet in isms_registers.xlsx. For each finding: fix it now, find the cause, act on the cause, then check it worked.",
          "Utilisez la feuille 'Actions correctives' de isms_registers_fr.xlsx. Pour chaque constat : corriger tout de suite, trouver la cause, agir sur la cause, puis vérifier que cela a marché.")])

    # 10 exceptions: accepted deviations, each with a compensating measure, an approver and an end date
    from . import register as _reg
    if not (ws.dir / "exceptions.csv").exists():
        with (ws.dir / "exceptions.csv").open("w", encoding="utf-8", newline="") as f:
            safecells.writer(f).writerow(_reg.EXC_COLS)
    exc = _reg.exceptions(ws, day)
    stw = {"expired": t("Expired", "Expirée"), "soon": t("Ends within 30 days", "Fin sous 30 jours"), "active": t("Active", "Active"), "closed": t("Closed", "Close")}
    ehead = [t("ID", "ID"), t("Control", "Mesure"), t("Rule not met", "Règle non respectée"), t("Why", "Pourquoi"), t("Compensating measure", "Mesure compensatoire"),
             t("Owner", "Responsable"), t("Approved by", "Approuvé par"), t("Approved on", "Approuvé le"), t("Ends on", "Fin le"), t("State", "État")]
    erows = [[e["id"], e["control"], e["rule"], e["reason"], e["compensating"], e["owner"], e["approved_by"], e["approved_on"], e["expires"], stw[e["state"]]] for e in exc]
    docs["10_exceptions"] = (t("Exceptions register", "Registre des dérogations"), "6.1.3, A.5.1", [
        t("When a rule cannot be met yet, it is not hidden: it is written here with the reason, a compensating measure, who approved it and when it ends. "
          "An expired exception is either renewed by management or closed.",
          "Quand une règle ne peut pas encore être respectée, on ne le cache pas : on l'écrit ici avec la raison, une mesure compensatoire, qui l'a approuvée et sa date de fin. "
          "Une dérogation expirée est renouvelée par la direction ou close."), "",
        *(_md_table(ehead, erows) if erows else [t("No exception recorded. Add lines to workspaces/<client>/exceptions.csv.",
                                                  "Aucune dérogation. Ajouter des lignes dans workspaces/<client>/exceptions.csv.")])])

    # 11 Statement of Applicability: every Annex A control, applicable or not and why, its status and proof
    from . import register as _reg2
    lines = {r["id"]: r for r in (_reg2.build(ws, day, lang)["iso27001"] or []) if r["type"] == "control"}
    why = {}
    for r in risks:
        for c in str(r[7]).split(", "):
            why.setdefault(c.split()[0] if c else c, []).append(r[0])
    stx = {"evidenced": t("In place, proven", "En place, prouvée"), "implemented": t("In place, proof to collect", "En place, preuve à fournir"),
           "documented": t("Written, not yet in place", "Rédigée, pas encore en place"), "in progress": t("In progress", "En cours"),
           "not started": t("Not started", "Non commencée"), "n/a": t("Not applicable", "Non applicable")}
    shead = [t("Control", "Mesure"), t("Title", "Intitulé"), t("Applicable", "Applicable"), t("Why", "Justification"),
             t("Status", "Statut"), t("Proof", "Preuve")]
    srows = []
    for c in sorted((k for k in titles if re.fullmatch(r"A\.[5-8]\.\d+", k)), key=lambda k: [int(x) for x in k[2:].split(".")]):
        r = lines.get(c, {})
        na = r.get("status") == "n/a"
        reason = (r.get("justification") or t("[TO COMPLETE: why it does not apply]", "[À COMPLÉTER : pourquoi elle ne s'applique pas]")) if na else \
            (t("Treats risks ", "Traite les risques ") + ", ".join(sorted(set(why[c]))) if c in why else t("Good practice for this scope; baseline of the policy", "Bonne pratique pour ce périmètre ; socle de la politique"))
        srows.append([c, titles[c], t("No", "Non") if na else t("Yes", "Oui"), reason,
                      stx.get(r.get("status"), t("Not assessed yet", "Pas encore évaluée")), (r.get("evidence") or "")[:120]])
    nna = sum(x[2] in ("No", "Non") for x in srows)
    docs["11_soa"] = (t("Statement of Applicability", "Déclaration d'applicabilité"), "6.1.3 d", [
        t(f"All {len(srows)} Annex A controls: {len(srows) - nna} applicable, {nna} not applicable. Each choice is justified by the risks it treats "
          f"(risk register 04) or, for a control left out, by why it does not apply. Management approves this statement with the risk treatment plan.",
          f"Les {len(srows)} mesures de l'annexe A : {len(srows) - nna} applicables, {nna} non applicables. Chaque choix est justifié par les risques traités "
          f"(registre des risques 04) ou, pour une mesure écartée, par la raison de son exclusion. La direction approuve cette déclaration avec le plan de traitement des risques."), "",
        *_md_table(shead, srows)])

    # 00 document register
    pols = sorted((ws.output / "policies").glob("*_fr.md" if fr else "*.md")) if (ws.output / "policies").exists() else []
    pols = [p for p in pols if fr or not p.stem.endswith("_fr")]
    review = (day + timedelta(days=365)).isoformat()
    dreg = [[k[:2], v[0], v[1], f"isms/{k}{gap._sfx(lang)}.md", "0.1 " + t("draft", "projet"), lead, t("Management", "Direction"), review] for k, v in docs.items()]
    dreg += [[f"P{n + 1}", p.stem.replace("_fr", "").replace("_polished", ""), "5.1", f"policies/{p.name}", "0.1 " + t("draft", "projet"), lead, t("Management", "Direction"), review]
             for n, p in enumerate(x for x in pols if "_polished" not in x.stem)]
    dhead = [t("Ref", "Réf."), t("Document", "Document"), t("ISO 27001 clause", "Clause ISO 27001"), t("File", "Fichier"), t("Version", "Version"),
             t("Owner", "Propriétaire"), t("Approved by", "Approuvé par"), t("Next review", "Prochaine revue")]
    docs["00_document_register"] = (t("Document register", "Registre des documents"), "7.5", [
        t("Every ISMS document with its version, owner and review date. Approve version 1.0 in a management meeting.",
          "Chaque document du SMSI avec sa version, son propriétaire et sa date de revue. Approuver la version 1.0 en réunion de direction."), "",
        *_md_table(dhead, dreg)])

    sheets = [(t("Assets", "Actifs"), ahd, [[a["id"], a["name"], a["type"], a["owner"], a["confidentiality"], a["integrity"], a["availability"]] for a in assets], None),
              (t("Interested parties", "Parties intéressées"), [t("Party", "Partie"), t("What they expect", "Ce qu'elle attend"), t("Type", "Type")], parties, None),
              (t("Risks", "Risques"), rhead, risks, (12, [t(x, y) for x, y in (("Reduce", "Réduire"), ("Avoid", "Éviter"), ("Share", "Partager"), ("Accept", "Accepter"))])),
              (t("Objectives", "Objectifs"), ohead, obj, None),
              (t("Training", "Formation"), thead, tr_rows, None),
              (t("Audit programme", "Programme d'audit"), ahead, audits, (5, [t(x, y) for x, y in (("Planned", "Prévu"), ("Done", "Fait"), ("Postponed", "Reporté"))])),
              (t("Exceptions", "Dérogations"), ehead, erows, (9, list(stw.values()))),
              (t("Statement of Applicability", "Déclaration d'applicabilité"), shead, srows, None),
              (t("Corrective actions", "Actions correctives"), chead, [], (9, [t(x, y) for x, y in (("Open", "Ouvert"), ("In progress", "En cours"), ("Closed", "Clos"))])),
              (t("Documents", "Documents"), dhead, dreg, None)]
    return docs, sheets, len(risks), len(high)


def _xlsx(path, sheets):
    wb = Workbook()
    wb.remove(wb.active)
    head_fill = PatternFill("solid", fgColor="1F3A5F")
    for title, head, rows, dv in sheets:
        sh = wb.create_sheet(title[:31])
        sh.append(head)
        for r in rows:
            sh.append(list(r))
        for c in sh[1]:
            c.font, c.fill = Font(bold=True, color="FFFFFF"), head_fill
        for i, h in enumerate(head, 1):
            longest = max([len(str(h))] + [len(str(r[i - 1])) for r in rows]) if rows else len(str(h))
            sh.column_dimensions[sh.cell(1, i).column_letter].width = min(60, max(10, longest + 2))
        for row in sh.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        sh.freeze_panes = "A2"
        if dv:
            col, opts = dv
            v = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
            sh.add_data_validation(v)
            letter = sh.cell(1, col + 1).column_letter
            v.add(f"{letter}2:{letter}{max(200, len(rows) + 50)}")
    safecells.as_text(wb)
    wb.save(path)


def run(ws, day=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    if not (ws.dir / "profile.json").exists():
        return "Run the intake first: assistant.py intake " + ws.slug
    d = date.fromisoformat(day) if day else date.today()
    docs, sheets, nr, nh = build(ws, d, lang)
    out = ws.output / "isms"
    out.mkdir(parents=True, exist_ok=True)
    sfx = gap._sfx(lang)
    for key, (title, clause, body) in docs.items():
        prof = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8"))
        owner = docmeta.lead(prof["answers"], fr)
        head = docmeta.header(title, ws.name, f"ISMS-{key[:2]}", d.isoformat(), owner, "ISO 27001 " + clause, fr, ws.fictional)
        tail = [] if key == "04_risk_register" else docmeta.history(d.isoformat(), owner, fr)
        (out / f"{key}{sfx}.md").write_text("\n".join(head + body + tail) + "\n", encoding="utf-8")
    _xlsx(out / f"isms_registers{sfx}.xlsx", sheets)
    return (f"{ws.label}: " + (f"SMSI : {len(docs)} documents, {nr} risques ({nh} encore élevé{"s" if nh > 1 else ""}). Écrit : output/isms/ et isms_registers{sfx}.xlsx"
                               if fr else f"ISMS: {len(docs)} documents, {nr} risks ({nh} still high). Written: output/isms/ and isms_registers{sfx}.xlsx"))
