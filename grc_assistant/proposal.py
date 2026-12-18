"""Proposal from the intake: phases, consultant days, a week-by-week plan and a price range.

The estimate scales with company size and with each framework that applies. The day rate comes from
"day_rate" in the client's workspace.json (default 500 EUR). It is a starting point for the
conversation, not a quote: the consultant adjusts it before sending.
"""
import json
import math
from datetime import date

from . import gap

SIZE = {"lt10": 0.7, "10_49": 1.0, "50_249": 1.4, "250p": 2.0}
# key: (days at size 1.0, scales with size, EN, FR)
EXTRA = {
    "gdpr": (2, True, "GDPR: record of processing, DPIA check, breach procedure", "RGPD : registre des traitements, AIPD, procédure de violation"),
    "dora": (5, True, "DORA: ICT risk framework, incident reporting, register of information, testing", "DORA : cadre de risque TIC, déclaration d'incidents, registre d'information, tests"),
    "dora_tp": (2, False, "DORA as a supplier: contract clauses and customer audits", "DORA côté prestataire : clauses contractuelles et audits clients"),
    "nis2": (3, True, "NIS2: registration, management duties, 24h/72h reporting", "NIS2 : enregistrement, obligations de la direction, signalement 24 h / 72 h"),
    "pci": (4, True, "PCI DSS: card data flows, segmentation, SAQ preparation", "PCI DSS : flux de données de cartes, segmentation, préparation du SAQ"),
    "cra": (3, True, "Cyber Resilience Act: product risk, vulnerability handling, SBOM", "CRA : risque produit, gestion des vulnérabilités, SBOM"),
    "aiact": (2, True, "AI Act: inventory, categories, AI literacy", "AI Act : inventaire, catégories, maîtrise de l'IA"),
    "iso42001": (5, True, "ISO 42001: AI management system and impact assessments", "ISO 42001 : système de management de l'IA et analyses d'impact"),
    "soc2": (4, True, "SOC 2: system description and control matrix", "SOC 2 : description du système et matrice de contrôles"),
    "hds": (4, True, "HDS: health data hosting requirements", "HDS : exigences d'hébergement des données de santé"),
    "lpm": (5, True, "OIV: ANSSI rules for vital systems", "OIV : règles de l'ANSSI pour les systèmes vitaux"),
    "secnumcloud": (6, True, "SecNumCloud qualification support", "Accompagnement à la qualification SecNumCloud"),
}


def _months_until(target, start):
    try:
        y, m = (int(x) for x in str(target)[:7].split("-"))
        return max(1, (y - start.year) * 12 + m - start.month)
    except ValueError:
        return None


def plan(ws, start):
    p = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8"))
    a, keys = p["answers"], {x["key"] for x in p["applies"]}
    k = SIZE.get(a.get("employees"), 1.0)
    cert = a.get("goal") in ("iso27001", "iso42001", "soc2")
    sup = len([x for x in a.get("key_suppliers", "").split(",") if x.strip()])
    phases = [  # (EN, FR, days, group)
        ("Kick-off and scoping", "Lancement et cadrage", 1, "start"),
        ("Document collection and review", "Collecte et revue des documents", round(2 + 2 * k), "assess"),
        ("ISO 27001 gap assessment and interviews", "Analyse d'écarts ISO 27001 et entretiens", round(4 * k), "assess"),
        ("Risk assessment and treatment plan", "Appréciation et plan de traitement des risques", round(3 * k), "assess"),
    ]
    for key, (d, scale, en, fr) in EXTRA.items():
        if key in keys:
            phases.append((en, fr, round(d * k) if scale else d, "comply"))
    if sup:
        phases.append(("Supplier assessments", "Évaluations des fournisseurs", max(1, round(sup * 0.5)), "comply"))
    phases.append(("Policies and procedures", "Politiques et procédures", round(5 * k), "build"))
    phases.append(("Awareness session for staff and management", "Sensibilisation des équipes et de la direction", 1, "build"))
    if cert:
        phases.append(("Internal audit and management review", "Audit interne et revue de direction", round(3 * k), "audit"))
        phases.append(("Certification audit support", "Accompagnement à l'audit de certification", 2, "audit"))
    months = _months_until(a.get("target_date", ""), start)
    reviews = months or 6
    phases.append(("Monthly steering and progress dashboard", "Pilotage mensuel et tableau de bord", math.ceil(reviews * 0.5), "run"))
    return p, phases, months


def run(ws, start=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    start = date.fromisoformat(start) if start else date.today()
    if not (ws.dir / "profile.json").exists():
        raise SystemExit(f"Scope the client first: assistant.py intake {ws.slug}")
    p, phases, months = plan(ws, start)
    rate = int(ws.meta.get("day_rate", 500))
    total = sum(x[2] for x in phases)
    per_week = 2.5
    weeks = math.ceil(total / per_week)
    low, high = round(total * rate * 0.85, -2), round(total * rate * 1.15, -2)
    a = p["answers"]
    title = "Proposition d'accompagnement" if fr else "Proposal"
    out = [f"# {title}{' :' if fr else ':'} {ws.name}", "",
           "> " + ("Estimation de départ calculée à partir du questionnaire de cadrage, à ajuster avant envoi."
                   if fr else "Starting estimate from the scoping questionnaire, to adjust before sending."), "",
           "## " + ("Contexte" if fr else "Context"), "",
           (f"{ws.name} ({p['labels'][lang]['sector']}, {p['labels'][lang]['employees'].lower()} "
            f"{'salariés' if fr else 'employees'}) " + (f"souhaite : {p['labels'][lang]['goal']}." if fr else
                                                        f"wants: {p['labels'][lang]['goal']}."))]
    if a.get("driver"):
        out.append(("Déclencheur : " if fr else "Trigger: ") + a["driver"] + ".")
    from .intake import tr
    law = [tr(x["name"], lang) for x in p["applies"] if x["type"] == "law"]
    cust = [tr(x["name"], lang) for x in p["applies"] if x["type"] == "contract"]
    if law:
        out.append(("Imposé par la loi : " if fr else "Imposed by law: ") + ", ".join(law) + ".")
    if cust:
        out.append(("Exigé par les clients : " if fr else "Required by customers: ") + ", ".join(cust) + ".")
    # Option 1: a small fixed-price start. A first sale should be small and certain; the full project comes after.
    keys = {x["key"] for x in p["applies"]}
    sd = 5 + (len(p["applies"]) >= 4) + bool(keys & {"dora", "pci", "nis2"})
    n0 = lambda v: f"{v:,.0f}".replace(",", "\u202f" if fr else ",")
    sprint = sd * rate
    out += ["", "## " + ("Option 1 : Sprint de préparation, pour commencer" if fr else "Option 1: Readiness Sprint, to start"), "",
            (f"**2 semaines, prix fixe : {n0(sprint)} € HT** ({sd} jours). Déduit à 100 % de l'option 2 si elle est signée dans les 60 jours." if fr else
             f"**2 weeks, fixed price: {n0(sprint)} EUR excl. VAT** ({sd} days). Fully credited against option 2 if signed within 60 days."), ""]
    out += ["- " + x for x in ((["Ce qui s'applique à vous : lois, contrats, autorités et dates",
                                 "Score de préparation ISO 27001" + (" et " + ", ".join(law) if law else ""),
                                 "Les 10 actions prioritaires, datées, avec un responsable",
                                 "Le questionnaire de votre banque ou client rempli (jusqu'à 100 questions), chaque réponse relue",
                                 "Un tableau de bord d'une page et 1 heure de restitution avec la direction"]) if fr else
                               ["What applies to you: laws, contracts, regulators and dates",
                                "ISO 27001 readiness score" + (" and " + ", ".join(law) if law else ""),
                                "Your top 10 actions, dated, each with an owner",
                                "Your bank's or client's questionnaire filled (up to 100 questions), every answer reviewed",
                                "A one-page dashboard and a 1-hour debrief with management"])]
    out += ["", ("Vos données restent sur mon poste de travail. L'IA prépare, je vérifie chaque ligne." if fr else
                 "Your data stays on my computer. AI prepares, I check every line.")]
    out += ["", "## " + ("Option 2 : Projet complet" if fr else "Option 2: Full project")]
    out += ["", "### " + ("Phases et charge" if fr else "Phases and effort"), "",
            f"| # | {'Phase' if fr else 'Phase'} | {'Jours' if fr else 'Days'} | {'Semaines' if fr else 'Weeks'} |", "|---|---|---|---|"]
    w = 0.0
    for i, (en, frl, d, _) in enumerate(phases, 1):
        if i == len(phases):
            span = f"1 → {weeks}"
        else:
            s0 = math.floor(w) + 1
            w += d / per_week
            span = f"{s0} → {max(s0, math.ceil(w))}"
        out.append(f"| {i} | {frl if fr else en} | {d} | {span} |")
    out.append(f"| | **Total** | **{total}** | **{weeks}** |")
    out += ["", "### " + ("Calendrier et budget" if fr else "Timeline and budget"), ""]
    out.append((f"- Environ {weeks} semaines à {per_week:g} jours par semaine." if fr else
                f"- About {weeks} weeks at {per_week:g} days per week.").replace(".", ",", 1) if fr else
               f"- About {weeks} weeks at {per_week:g} days per week.")
    if months:
        fits = weeks <= months * 4.3
        out.append((f"- Date cible {a['target_date']} : {months} mois, " + ("le planning tient." if fits else "trop court, prévoir plus de jours par semaine ou décaler la date."))
                   if fr else f"- Target date {a['target_date']}: {months} months, " + ("the plan fits." if fits else "too short: more days per week or a later date."))
    n = lambda v: f"{v:,.0f}".replace(",", "\u202f" if fr else ",")
    out.append(f"- Budget indicatif : {n(low)} à {n(high)} € HT ({total} jours à {rate} € par jour, ±15 %)." if fr else
               f"- Indicative budget: {n(low)} to {n(high)} EUR excl. VAT ({total} days at {rate} EUR per day, ±15%).")
    if a.get("goal") == "iso27001":
        out.append("- " + ("Prévoir environ 3 mois de fonctionnement réel du SMSI avant l'audit de certification : l'auditeur demande des enregistrements (revues d'accès, incidents, audit interne, revue de direction), pas seulement des documents."
                           if fr else "Plan about 3 months of the ISMS actually running before the certification audit: auditors ask for records (access reviews, incidents, internal audit, management review), not only documents."))
    if any(x["check"] for x in p["applies"]):
        out.append("- " + ("Certains points sont à confirmer : la charge peut évoluer." if fr else "Some items are still to confirm: effort may change."))
    out += ["", "### " + ("Livrables" if fr else "Deliverables"), ""]
    out += ["- " + x for x in ((["Rapport de cadrage et liste des documents demandés", "Analyse d'écarts, plan d'action daté, déclaration d'applicabilité",
                                 "Registre des risques et plan de traitement", "Politiques et procédures rédigées",
                                 "Tableau de bord mensuel (FR/EN)"]) if fr else
                               ["Scoping report and evidence request list", "Gap analysis, dated action plan, Statement of Applicability",
                                "Risk register and treatment plan", "Written policies and procedures", "Monthly dashboard (EN/FR)"])]
    path = ws.output / f"proposal{gap._sfx(lang)}.md"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return (f"{ws.label}: sprint {sd} days fixed at {sprint:,.0f} EUR, then full project {total} days over about {weeks} weeks, "
            f"{low:,.0f} to {high:,.0f} EUR at {rate}/day. Written: output/{path.name}")
