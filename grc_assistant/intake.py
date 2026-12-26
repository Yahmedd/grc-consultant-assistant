"""Client intake: the scoping questions a consultancy asks before any audit, and what follows from the answers.

  init  -> intake.xlsx in the client folder (drop-down answers, EN or FR) to send to the client
  run   -> reads the returned intake.xlsx, decides which laws, contracts and standards apply and why,
           names the regulators, writes profile.json and output/scoping.md

The rules are a first screening for the EU, France, the UK, Tunisia and Morocco. Every result says
why it applies; anything marked "check" needs confirmation with the client or legal counsel.
"""
import json

from . import gap
from . import safecells

YES, NO = ("yes", "Yes", "Oui"), ("no", "No", "Non")
YN = [YES, NO]

COUNTRIES = [("fr", "France", "France"), ("be", "Belgium", "Belgique"), ("lu", "Luxembourg", "Luxembourg"),
             ("de", "Germany", "Allemagne"), ("es", "Spain", "Espagne"), ("it", "Italy", "Italie"),
             ("nl", "Netherlands", "Pays-Bas"), ("ie", "Ireland", "Irlande"),
             ("other_eu", "Other EU country", "Autre pays de l'UE"), ("uk", "United Kingdom", "Royaume-Uni"),
             ("us", "United States", "États-Unis"), ("tn", "Tunisia", "Tunisie"), ("ma", "Morocco", "Maroc"),
             ("other", "Other", "Autre")]
EU = {"fr", "be", "lu", "de", "es", "it", "nl", "ie", "other_eu"}

SECTORS = [("bank", "Bank (credit institution)", "Banque (établissement de crédit)"),
           ("payment", "Payment or e-money institution", "Établissement de paiement ou de monnaie électronique"),
           ("insurance", "Insurance", "Assurance"), ("investment", "Investment firm or asset manager", "Entreprise d'investissement ou gestion d'actifs"),
           ("health", "Healthcare provider", "Établissement de santé"), ("energy", "Energy", "Énergie"),
           ("transport", "Transport", "Transport"),
           ("digital_infra", "Cloud, data centre, DNS or telecom", "Cloud, centre de données, DNS ou télécoms"),
           ("msp", "Managed IT or security services (B2B)", "Services informatiques ou de sécurité infogérés (B2B)"),
           ("saas", "Software or SaaS", "Logiciel ou SaaS"), ("manufacturing", "Manufacturing", "Industrie"),
           ("public", "Public administration", "Administration publique"), ("retail", "Retail or e-commerce", "Commerce ou e-commerce"),
           ("other", "Other", "Autre")]
EMPLOYEES = [("lt10", "Fewer than 10", "Moins de 10"), ("10_49", "10 to 49", "10 à 49"),
             ("50_249", "50 to 249", "50 à 249"), ("250p", "250 or more", "250 ou plus")]
TURNOVER = [("lt10", "Under 10 M€", "Moins de 10 M€"), ("10_50", "10 to 50 M€", "10 à 50 M€"), ("gt50", "Over 50 M€", "Plus de 50 M€")]
AI = [("none", "We do not use AI", "Nous n'utilisons pas d'IA"),
      ("use", "Staff use AI tools from vendors", "Les équipes utilisent des outils d'IA du marché"),
      ("deploy", "Our product uses a vendor AI model", "Notre produit utilise un modèle d'IA d'un fournisseur"),
      ("develop", "We build or train our own models", "Nous développons ou entraînons nos propres modèles")]
GOALS = [("iso27001", "ISO 27001 certification", "Certification ISO 27001"), ("soc2", "SOC 2 report", "Rapport SOC 2"),
         ("iso42001", "ISO 42001 certification", "Certification ISO 42001"),
         ("regulation", "Comply with a regulation", "Se conformer à une réglementation"),
         ("questionnaires", "Answer customer questionnaires", "Répondre aux questionnaires clients"),
         ("improve", "Improve security in general", "Améliorer la sécurité en général")]
LANGS = [("en", "English", "Anglais"), ("fr", "French", "Français")]

# id, section, question EN, question FR, options (None = free text)
QUESTIONS = [
    ("name", "Company", "Company name", "Nom de l'entreprise", None),
    ("country", "Company", "Country of the head office", "Pays du siège", COUNTRIES),
    ("eu_customers", "Company", "Do you sell to customers in the EU?", "Vendez-vous à des clients dans l'UE ?", YN),
    ("sector", "Company", "Main activity", "Activité principale", SECTORS),
    ("employees", "Company", "Number of employees", "Nombre de salariés", EMPLOYEES),
    ("turnover", "Company", "Yearly turnover", "Chiffre d'affaires annuel", TURNOVER),
    ("languages", "Company", "Working languages", "Langues de travail", None),
    ("report_lang", "Company", "Language for our reports", "Langue de nos rapports", LANGS),
    ("personal_data", "Data and products", "Do you process personal data (customers, staff, users)?", "Traitez-vous des données personnelles (clients, salariés, utilisateurs) ?", YN),
    ("health_hosting", "Data and products", "Do you host health data for others (hospitals, clinics, health apps)?", "Hébergez-vous des données de santé pour le compte de tiers (hôpitaux, cliniques, applis santé) ?", YN),
    ("card_data", "Data and products", "Do you store, process or transmit payment card data?", "Stockez-vous, traitez-vous ou transmettez-vous des données de cartes bancaires ?", YN),
    ("digital_products", "Data and products", "Do you sell software or connected devices that customers install or run themselves?", "Vendez-vous des logiciels ou objets connectés que vos clients installent ou font fonctionner eux-mêmes ?", YN),
    ("ai", "Data and products", "How do you use artificial intelligence?", "Comment utilisez-vous l'intelligence artificielle ?", AI),
    ("fin_clients", "Customers and obligations", "Do you provide IT services to banks, insurers or other financial companies?", "Fournissez-vous des services informatiques à des banques, assureurs ou autres sociétés financières ?", YN),
    ("public_cloud", "Customers and obligations", "Do you sell cloud services to French public bodies handling sensitive data?", "Vendez-vous des services cloud à des organismes publics français qui traitent des données sensibles ?", YN),
    ("oiv", "Customers and obligations", "Has the state designated you as a critical operator (OIV, OSE or similar)?", "L'État vous a-t-il désigné opérateur critique (OIV, OSE ou équivalent) ?", YN),
    ("us_soc2", "Customers and obligations", "Do customers (often US ones) ask for a SOC 2 report?", "Des clients (souvent américains) demandent-ils un rapport SOC 2 ?", YN),
    ("customer_iso", "Customers and obligations", "Do customers ask for an ISO 27001 certificate?", "Des clients demandent-ils un certificat ISO 27001 ?", YN),
    ("goal", "Goals", "Main goal of this project", "Objectif principal du projet", GOALS),
    ("target_date", "Goals", "Target date (for example 2027-06)", "Date cible (par exemple 2027-06)", None),
    ("driver", "Goals", "What triggered this project?", "Qu'est-ce qui a déclenché ce projet ?", None),
    ("security_lead", "Current state", "Is someone in charge of security (CISO, RSSI or IT lead)?", "Quelqu'un est-il en charge de la sécurité (RSSI ou responsable IT) ?", YN),
    ("certifications", "Current state", "Certifications you already hold", "Certifications déjà obtenues", None),
    ("hosting", "Current state", "Where are your systems hosted (cloud providers, own servers)?", "Où sont hébergés vos systèmes (fournisseurs cloud, serveurs propres) ?", None),
    ("incident", "Current state", "Any security incident in the last 12 months?", "Un incident de sécurité ces 12 derniers mois ?", YN),
    ("key_suppliers", "Current state", "Your most critical suppliers", "Vos fournisseurs les plus critiques", None),
]
SECTION_FR = {"Company": "Entreprise", "Data and products": "Données et produits",
              "Customers and obligations": "Clients et obligations", "Goals": "Objectifs", "Current state": "Situation actuelle"}

DPA = {"fr": "CNIL", "be": "APD-GBA", "lu": "CNPD", "de": "BfDI and the Länder authorities", "es": "AEPD", "it": "Garante privacy",
       "nl": "Autoriteit Persoonsgegevens", "ie": "Data Protection Commission", "uk": "ICO", "tn": "INPDP", "ma": "CNDP"}
CYBER = {"fr": "ANSSI", "be": "CCB", "lu": "ILR", "de": "BSI", "it": "ACN", "ie": "NCSC Ireland", "tn": "ANCS", "ma": "DGSSI"}
FIN = {"fr": "ACPR (and AMF for investment firms)", "be": "NBB and FSMA", "lu": "CSSF", "de": "BaFin", "es": "Banco de España",
       "it": "Banca d'Italia", "nl": "DNB", "ie": "Central Bank of Ireland", "tn": "BCT", "ma": "Bank Al-Maghrib"}

ANNEX1 = {"bank", "energy", "transport", "health", "digital_infra", "msp", "public"}
FINANCE = {"bank", "payment", "insurance", "investment"}

FR_TEXT = {
    "GDPR": "RGPD", "AI Act": "AI Act (RIA)", "Cyber Resilience Act": "Cyber Resilience Act (CRA)",
    "the data protection authority where you serve customers, through an EU representative (Art. 27)":
        "l'autorité de protection des données là où vous servez vos clients, via un représentant dans l'UE (art. 27)",
    "BfDI and the Länder authorities": "BfDI et autorités des Länder", "ACPR (and AMF for investment firms)": "ACPR (et AMF pour les entreprises d'investissement)",
    "NBB and FSMA": "BNB et FSMA", "your financial supervisor": "votre autorité de supervision financière",
    "your customers' supervisors": "les superviseurs de vos clients", "the national cybersecurity authority": "l'autorité nationale de cybersécurité",
    "your acquiring bank": "votre banque acquéreuse", "market surveillance authority; incidents via ENISA": "autorité de surveillance du marché ; incidents via l'ENISA",
    "Agence du numérique en santé, accredited certification body": "Agence du numérique en santé, organisme certificateur accrédité",
    "ANSSI (qualification)": "ANSSI (qualification)", "national market surveillance authority (to confirm)": "autorité nationale de surveillance du marché (à confirmer)",
    "accredited certification body": "organisme certificateur accrédité", "CPA firm (auditor)": "cabinet d'audit CPA",
    "in force since May 2018": "en vigueur depuis mai 2018", "applies since 17 January 2025": "applicable depuis le 17 janvier 2025",
    "check the national transposition law": "vérifier la loi nationale de transposition",
    "all v4 requirements mandatory since 31 March 2025": "toutes les exigences v4 obligatoires depuis le 31 mars 2025",
    "reporting since 11 Sep 2026, full application 11 Dec 2027": "signalement depuis le 11 sept. 2026, application complète le 11 déc. 2027",
    "bans and AI literacy since Feb 2025; high-risk rules from Dec 2027": "interdictions et maîtrise de l'IA depuis févr. 2025 ; règles haut risque à partir de déc. 2027",
}


def tr(text, lang):
    return FR_TEXT.get(text, text) if lang == "fr" else text


TYPE = {"en": {"law": "Imposed by law", "contract": "Required by customers", "chosen": "Chosen by you"},
        "fr": {"law": "Imposé par la loi", "contract": "Exigé par les clients", "chosen": "Choisi par vous"}}


def _label(opts, value, lang):
    for o in opts:
        if o[0] == value:
            return o[2] if lang == "fr" else o[1]
    return value


def init(ws, lang=None, force=False):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    lang = gap._lang(ws, lang)
    path = ws.dir / "intake.xlsx"
    if path.exists() and not force:
        raise SystemExit(f"{path.name} already exists in the client folder (add --force to replace it).")
    fr = lang == "fr"
    wb = Workbook()
    s = wb.active
    s.title = "Questionnaire"
    s["B1"] = ("Questionnaire de cadrage" if fr else "Scoping questionnaire") + f" · {ws.name}"
    s["B1"].font = Font(bold=True, size=14)
    s["B2"] = ("Répondez dans la colonne D. Les listes déroulantes proposent les réponses possibles. Rien n'est obligatoire : "
               "laissez vide ce que vous ne savez pas, nous en parlerons." if fr else
               "Answer in column D. Drop-down lists show the possible answers. Nothing is mandatory: "
               "leave blank what you do not know and we will discuss it.")
    head = ["ID", "Section", "Question", "Réponse" if fr else "Answer", "Commentaire" if fr else "Comment"]
    for c, h in enumerate(head, 1):
        cell = s.cell(4, c, h)
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1B64BE")
    lists = wb.create_sheet("lists")
    col = 0
    for i, (qid, sec, en, frq, opts) in enumerate(QUESTIONS, 5):
        s.cell(i, 1, qid)
        s.cell(i, 2, SECTION_FR[sec] if fr else sec)
        s.cell(i, 3, frq if fr else en).alignment = Alignment(wrap_text=True, vertical="top")
        s.cell(i, 4).fill = PatternFill("solid", fgColor="FFF7E0")
        if opts:
            col += 1
            letter = lists.cell(1, col).column_letter
            for r, o in enumerate(opts, 1):
                lists.cell(r, col, o[2] if fr else o[1])
            dv = DataValidation(type="list", formula1=f"=lists!${letter}$1:${letter}${len(opts)}", allow_blank=True)
            s.add_data_validation(dv)
            dv.add(s.cell(i, 4))
    lists.sheet_state = "hidden"
    s.column_dimensions["A"].hidden = True
    for letter, w in (("B", 22), ("C", 62), ("D", 38), ("E", 34)):
        s.column_dimensions[letter].width = w
    s.freeze_panes = "C5"
    safecells.as_text(wb)
    wb.save(path)
    return (f"{ws.label}: intake.xlsx written to the client folder ({len(QUESTIONS)} questions, {'French' if fr else 'English'}). "
            f"Send it to the client, put the answered file back in the same place, then run: assistant.py intake {ws.slug}")


def read_answers(ws):
    from openpyxl import load_workbook
    path = ws.dir / "intake.xlsx"
    if not path.exists():
        raise SystemExit(f"No intake.xlsx for {ws.slug}. Create it with: assistant.py intake {ws.slug} init")
    s = load_workbook(path, data_only=True)["Questionnaire"]
    opts = {q[0]: q[4] for q in QUESTIONS}
    out = {}
    for row in s.iter_rows(min_row=5, values_only=True):
        qid, val = row[0], row[3]
        if qid not in opts or val in (None, ""):
            continue
        val = str(val).strip()
        if opts[qid]:
            match = [o[0] for o in opts[qid] if val.lower() in (o[0].lower(), o[1].lower(), o[2].lower())]
            val = match[0] if match else val
        out[qid] = val
    return out


def decide(a):
    """Apply the screening rules. Returns (applies, not_applicable, regulators)."""
    c = a.get("country", "")
    eu = c in EU
    eu_market = eu or a.get("eu_customers") == "yes"
    sector = a.get("sector", "")
    medium = a.get("employees") in ("50_249", "250p") or a.get("turnover") in ("10_50", "gt50")
    large = a.get("employees") == "250p" or a.get("turnover") == "gt50"
    yes = lambda k: a.get(k) == "yes"
    ap, na = [], []

    def add(lst, key, name, kind, why_en, why_fr, regulator="", when="", ring="", check=False):
        lst.append({"key": key, "name": name, "type": kind, "why": {"en": why_en, "fr": why_fr},
                    "regulator": regulator, "when": when, "ring": ring, "check": check})

    # personal data
    if yes("personal_data") and eu_market:
        add(ap, "gdpr", "GDPR", "law", "You process personal data of people in the EU.",
            "Vous traitez des données personnelles de personnes situées dans l'UE.",
            DPA.get(c, "the data protection authority where you serve customers, through an EU representative (Art. 27)"),
            "in force since May 2018", "GDPR")
    elif yes("personal_data") and c == "uk":
        add(ap, "ukgdpr", "UK GDPR and Data Protection Act 2018", "law", "You process personal data in the UK.",
            "Vous traitez des données personnelles au Royaume-Uni.", "ICO")
    elif not yes("personal_data"):
        add(na, "gdpr", "GDPR", "law", "No personal data processing was declared.", "Aucun traitement de données personnelles déclaré.")
    if yes("personal_data") and c == "tn":
        add(ap, "tn_dp", "Organic law 2004-63 (personal data)", "law", "You process personal data in Tunisia.",
            "Vous traitez des données personnelles en Tunisie.", "INPDP")
    if yes("personal_data") and c == "ma":
        add(ap, "ma_dp", "Law 09-08 (personal data)", "law", "You process personal data in Morocco.",
            "Vous traitez des données personnelles au Maroc.", "CNDP")

    # financial sector
    if sector in FINANCE and eu:
        add(ap, "dora", "DORA", "law", "You are a regulated financial entity in the EU.",
            "Vous êtes une entité financière régulée dans l'UE.", FIN.get(c, "your financial supervisor"),
            "applies since 17 January 2025", "DORA")
    elif yes("fin_clients") and eu_market:
        add(ap, "dora_tp", "DORA (as an ICT supplier)", "contract",
            "Your financial customers must put DORA clauses in your contract (Art. 30), list you in their register of information and may audit you.",
            "Vos clients financiers doivent inclure les clauses DORA dans votre contrat (art. 30), vous inscrire à leur registre d'information et peuvent vous auditer.",
            "your customers' supervisors", "applies since 17 January 2025", "DORA")
    else:
        add(na, "dora", "DORA", "law", "You are not a financial entity and do not serve financial companies.",
            "Vous n'êtes pas une entité financière et ne servez pas de sociétés financières.")

    # NIS2
    if eu and sector in FINANCE:
        add(na, "nis2", "NIS2", "law", "For financial entities DORA applies instead of NIS2 for ICT risk.",
            "Pour les entités financières, DORA s'applique à la place de NIS2 pour le risque numérique.")
    elif eu and sector == "digital_infra":
        add(ap, "nis2", "NIS2", "law", "Digital infrastructure is a high-criticality sector; some services (DNS, trust services) are in scope whatever the size.",
            "Les infrastructures numériques sont un secteur hautement critique ; certains services (DNS, services de confiance) sont concernés quelle que soit la taille.",
            CYBER.get(c, "the national cybersecurity authority"), "check the national transposition law", "NIS2", check=not medium)
    elif eu and sector in ANNEX1 and medium:
        kind = "essential" if large else "important"
        add(ap, "nis2", f"NIS2 ({kind} entity)", "law", f"Your sector is listed in NIS2 and your size makes you an {kind} entity.",
            f"Votre secteur est listé par NIS2 et votre taille fait de vous une entité {'essentielle' if large else 'importante'}.",
            CYBER.get(c, "the national cybersecurity authority"), "check the national transposition law", "NIS2")
    elif eu and sector == "saas" and medium:
        add(ap, "nis2", "NIS2", "law", "A medium or large SaaS company is usually a cloud computing service provider under NIS2.",
            "Une entreprise SaaS moyenne ou grande est en général un fournisseur de services d'informatique en nuage au sens de NIS2.",
            CYBER.get(c, "the national cybersecurity authority"), "check the national transposition law", "NIS2", check=True)
    elif eu and (sector in ANNEX1 | {"saas", "manufacturing"}) and not medium:
        add(na, "nis2", "NIS2", "law", "Your sector is listed but you are below the size threshold (50 staff or 10 M€).",
            "Votre secteur est listé mais vous êtes sous le seuil de taille (50 salariés ou 10 M€).")
    elif eu and sector == "manufacturing" and medium:
        add(ap, "nis2", "NIS2 (important entity)", "law", "Some manufacturing (medical devices, electronics, machinery, vehicles) is listed in NIS2 Annex II.",
            "Certaines industries (dispositifs médicaux, électronique, machines, véhicules) sont listées à l'annexe II de NIS2.",
            CYBER.get(c, "the national cybersecurity authority"), "check the national transposition law", "NIS2", check=True)
    elif eu:
        add(na, "nis2", "NIS2", "law", "Your sector is not listed in NIS2.", "Votre secteur n'est pas listé par NIS2.")
    if c == "tn":
        add(ap, "tn_cyber", "Decree-law 2023-17 on cybersecurity", "law", "Tunisian operators listed by the decree must run periodic security audits.",
            "Les opérateurs tunisiens visés par le décret doivent réaliser des audits de sécurité périodiques.", "ANCS", check=True)
    if c == "ma":
        add(ap, "ma_cyber", "Law 05-20 on cybersecurity", "law", "Moroccan public bodies and critical operators have security duties.",
            "Les organismes publics et opérateurs critiques marocains ont des obligations de sécurité.", "DGSSI", check=True)

    # products, payments, health, critical operators
    if yes("card_data"):
        add(ap, "pci", "PCI DSS v4.0.1", "contract", "You handle payment card data; card brands impose it through your acquirer.",
            "Vous manipulez des données de cartes ; les réseaux de cartes l'imposent via votre acquéreur.",
            "your acquiring bank", "all v4 requirements mandatory since 31 March 2025")
    else:
        add(na, "pci", "PCI DSS", "contract", "No payment card data declared.", "Aucune donnée de carte déclarée.")
    if yes("digital_products") and eu_market:
        add(ap, "cra", "Cyber Resilience Act", "law", "You place software or connected products on the EU market.",
            "Vous mettez des logiciels ou produits connectés sur le marché de l'UE.", "market surveillance authority; incidents via ENISA",
            "reporting since 11 Sep 2026, full application 11 Dec 2027")
    else:
        add(na, "cra", "Cyber Resilience Act", "law", "You do not sell software or devices that customers run themselves.",
            "Vous ne vendez pas de logiciels ou d'objets que les clients font fonctionner eux-mêmes.")
    if yes("health_hosting") and c == "fr":
        add(ap, "hds", "HDS certification", "law", "Hosting health data for others in France requires HDS certification (Public Health Code L.1111-8).",
            "Héberger des données de santé pour des tiers en France impose la certification HDS (Code de la santé publique L.1111-8).",
            "Agence du numérique en santé, accredited certification body")
    if yes("oiv") and c == "fr":
        add(ap, "lpm", "Military Programming Law (OIV)", "law", "As a designated operator you must apply ANSSI rules to your vital systems.",
            "En tant qu'opérateur désigné, vous appliquez les règles de l'ANSSI à vos systèmes d'importance vitale.", "ANSSI")
    if yes("public_cloud") and c == "fr":
        add(ap, "secnumcloud", "SecNumCloud qualification", "contract", "French public buyers require it for sensitive data in the cloud.",
            "Les acheteurs publics français l'exigent pour les données sensibles dans le cloud.", "ANSSI (qualification)")

    # AI
    ai = a.get("ai", "none")
    if ai != "none" and eu_market:
        role = {"use": "deployer (AI literacy for staff, Art. 4)", "deploy": "deployer, possibly provider of your AI features",
                "develop": "provider of the AI systems you build"}[ai]
        role_fr = {"use": "déployeur (maîtrise de l'IA par les équipes, art. 4)", "deploy": "déployeur, voire fournisseur de vos fonctions d'IA",
                   "develop": "fournisseur des systèmes d'IA que vous développez"}[ai]
        add(ap, "aiact", "AI Act", "law", f"You use AI in the EU; your role: {role}. Run the AI module to classify each system.",
            f"Vous utilisez l'IA dans l'UE ; votre rôle : {role_fr}. Lancez le module IA pour classer chaque système.",
            "national market surveillance authority (to confirm)", "bans and AI literacy since Feb 2025; high-risk rules from Dec 2027")
    else:
        add(na, "aiact", "AI Act", "law", "No AI use declared.", "Aucun usage de l'IA déclaré.")

    # customer demands and chosen standards
    goal = a.get("goal", "")
    if yes("customer_iso"):
        add(ap, "iso27001", "ISO 27001", "contract", "Customers ask for the certificate.", "Des clients demandent le certificat.", "accredited certification body")
    else:
        add(ap, "iso27001", "ISO 27001", "chosen", "The backbone of this work: every regulation here is scored through its controls.",
            "La colonne vertébrale du travail : chaque réglementation est évaluée à travers ses mesures.", "accredited certification body")
    if yes("us_soc2"):
        add(ap, "soc2", "SOC 2", "contract", "Customers ask for a SOC 2 report.", "Des clients demandent un rapport SOC 2.", "CPA firm (auditor)", ring="SOC 2")
    elif goal == "soc2":
        add(ap, "soc2", "SOC 2", "chosen", "You chose to obtain a SOC 2 report.", "Vous avez choisi d'obtenir un rapport SOC 2.", "CPA firm (auditor)", ring="SOC 2")
    if ai in ("deploy", "develop") or goal == "iso42001":
        add(ap, "iso42001", "ISO 42001", "contract" if goal == "iso42001" else "chosen",
            "AI is part of your product: an AI management system shows customers you govern it.",
            "L'IA fait partie de votre produit : un système de management de l'IA montre à vos clients que vous la maîtrisez.",
            "accredited certification body", ring="ISO 42001")
    regs = []
    for x in ap:
        for r in [x["regulator"]] if x["regulator"] else []:
            if r not in regs:
                regs.append(r)
    return ap, na, regs


def run(ws, lang=None):
    a = read_answers(ws)
    ap, na, regs = decide(a)
    lang = a.get("report_lang") or gap._lang(ws, lang)
    if a.get("report_lang") and ws.meta.get("language") != a["report_lang"]:
        ws.meta["language"] = a["report_lang"]
        (ws.dir / "workspace.json").write_text(json.dumps(ws.meta, indent=2, ensure_ascii=False), encoding="utf-8")
    open_q = [q[0] for q in QUESTIONS if q[0] not in a]
    profile = {"answers": a, "applies": ap, "not_applicable": na, "regulators": regs, "open_questions": open_q,
               "labels": {lg: {"country": _label(COUNTRIES, a.get("country", ""), lg), "sector": _label(SECTORS, a.get("sector", ""), lg),
                               "employees": _label(EMPLOYEES, a.get("employees", ""), lg), "turnover": _label(TURNOVER, a.get("turnover", ""), lg),
                               "ai": _label(AI, a.get("ai", ""), lg), "goal": _label(GOALS, a.get("goal", ""), lg)} for lg in ("en", "fr")}}
    (ws.dir / "profile.json").write_text(json.dumps(profile, indent=2, ensure_ascii=False), encoding="utf-8")
    for lg in ("en", "fr"):
        _report(ws, profile, lg)
    law = sum(x["type"] == "law" for x in ap)
    return (f"{ws.label}: {len(ap)} frameworks apply ({law} imposed by law), {len(na)} checked and not applicable, "
            f"{len(regs)} regulators, {len(open_q)} open questions. Written: profile.json, output/scoping.md, output/scoping_fr.md")


def _report(ws, p, lang):
    fr = lang == "fr"
    L, a, T = p["labels"][lang], p["answers"], TYPE[lang]
    out = [f"# {'Cadrage' if fr else 'Scoping'} : {ws.name}" if fr else f"# Scoping: {ws.name}", "",
           "> " + ("Premier filtrage à partir du questionnaire de cadrage, à confirmer avec un conseil juridique."
                   if fr else "First screening from the scoping questionnaire, to confirm with legal counsel."), "",
           "## " + ("Profil" if fr else "Profile"), "",
           f"| {'Élément' if fr else 'Item'} | {'Réponse' if fr else 'Answer'} |", "|---|---|"]
    for k, en, frl in (("country", "Country", "Pays"), ("sector", "Activity", "Activité"), ("employees", "Employees", "Salariés"),
                       ("turnover", "Turnover", "Chiffre d'affaires"), ("ai", "AI", "IA"), ("goal", "Goal", "Objectif")):
        out.append(f"| {frl if fr else en} | {L[k] or '-'} |")
    for k, en, frl in (("languages", "Languages", "Langues"), ("target_date", "Target date", "Date cible"), ("driver", "Trigger", "Déclencheur")):
        out.append(f"| {frl if fr else en} | {a.get(k, '-')} |")
    for kind in ("law", "contract", "chosen"):
        rows = [x for x in p["applies"] if x["type"] == kind]
        if rows:
            out += ["", f"## {T[kind]}", ""]
            for x in rows:
                extra = " · ".join(tr(v, lang) for v in (x["regulator"], x["when"]) if v)
                flag = " **(" + ("à confirmer" if fr else "to confirm") + ")**" if x["check"] else ""
                out.append(f"- **{tr(x['name'], lang)}**{flag}: {x['why'][lang]}" + (f" _{extra}_" if extra else ""))
    if p["not_applicable"]:
        out += ["", "## " + ("Vérifié, ne s'applique pas" if fr else "Checked, does not apply"), ""]
        out += [f"- {tr(x['name'], lang)}: {x['why'][lang]}" for x in p["not_applicable"]]
    out += ["", "## " + ("Autorités et organismes à connaître" if fr else "Regulators and bodies to know"), ""] + [f"- {tr(r, lang)}" for r in p["regulators"]]
    if p["open_questions"]:
        q = {x[0]: (x[3] if fr else x[2]) for x in QUESTIONS}
        out += ["", "## " + ("Questions ouvertes" if fr else "Open questions"), ""] + [f"- {q[i]}" for i in p["open_questions"]]
    (ws.output / f"scoping{gap._sfx(lang)}.md").write_text("\n".join(out) + "\n", encoding="utf-8")
