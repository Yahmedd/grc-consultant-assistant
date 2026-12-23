"""Sector templates for the EBIOS RM draft. Every value here is a starting point for the workshops, not a finding.

Two templates: a payment institution (fraud, cybercrime, card data in PCI scope) and an AI SaaS company
(model and data theft, software supply chain). Wording is my own, not the ANSSI guide's text.
ATT&CK IDs are MITRE ATT&CK Enterprise technique IDs.
"""

FIN_SECTORS = ("payment", "bank", "credit", "insurance", "invest", "emoney", "finance", "fintech")

TO_CONFIRM = ("[TO CONFIRM in workshop]", "[À CONFIRMER en atelier]")

# Severity scale (1-4) and likelihood scale (V1-V4), my wording
SEVERITY = [(1, "Minor: absorbed in the normal course of work", "Mineure : absorbée dans le fonctionnement normal"),
            (2, "Significant: visible to some customers, fixed in days", "Significative : visible par certains clients, réglée en quelques jours"),
            (3, "Serious: lasting harm to customers, money or compliance", "Grave : dommage durable pour les clients, les finances ou la conformité"),
            (4, "Critical: threatens the licence, the main contracts or the company itself", "Critique : menace l'agrément, les contrats principaux ou l'entreprise elle-même")]
LIKELIHOOD = [(1, "Unlikely: needs rare skills and luck", "Peu vraisemblable : demande des moyens rares et de la chance"),
              (2, "Plausible: possible for a motivated attacker", "Plausible : à la portée d'un attaquant motivé"),
              (3, "Likely: seen often against similar companies", "Très vraisemblable : observé souvent contre des entreprises comparables"),
              (4, "Near certain: the path is open today", "Quasi certain : le chemin est ouvert aujourd'hui")]

PHASES = {"know": ("Know", "Connaître"), "enter": ("Get in", "Entrer"), "find": ("Find", "Trouver"), "exploit": ("Exploit", "Exploiter")}
CRIT = {"A": ("Availability", "Disponibilité"), "I": ("Integrity", "Intégrité"), "C": ("Confidentiality", "Confidentialité")}

# Missions of the organisation (EN, FR)
MISSIONS = {
    "fin": [("Move customers' money safely and on time", "Faire circuler l'argent des clients de façon sûre et dans les délais"),
            ("Keep the payment licence and the partner bank's trust", "Garder l'agrément de paiement et la confiance de la banque partenaire"),
            ("Detect and stop fraud before customers lose money", "Détecter et arrêter la fraude avant que les clients ne perdent de l'argent")],
    "saas": [("Deliver a reliable AI service to business customers", "Fournir un service d'IA fiable aux clients professionnels"),
             ("Keep customer data and trained models confidential", "Garder confidentiels les données clients et les modèles entraînés"),
             ("Ship product updates that customers can trust", "Livrer des mises à jour produit auxquelles les clients peuvent se fier")],
}

# Information business values (in addition to the BIA activities): id, EN, FR, asset keys that carry them
INFO_VALUES = {
    "fin": [("BV-CARD", "Card and payment data", "Données de cartes et de paiement", ["card", "customer", "hosting"]),
            ("BV-CUST", "Customer identity data (KYC)", "Données d'identité des clients (KYC)", ["customer", "hosting"]),
            ("BV-RULES", "Fraud detection rules and scores", "Règles et scores de détection de la fraude", ["ai", "hosting"])],
    "saas": [("BV-MODEL", "Trained models and their weights", "Modèles entraînés et leurs poids", ["ai", "hosting", "product"]),
             ("BV-DATA", "Customer data and training data", "Données clients et données d'entraînement", ["customer", "hosting"]),
             ("BV-CODE", "Source code and release pipeline", "Code source et chaîne de mise en production", ["product", "hosting", "devices"])],
}

# Feared events: id, business value, criterion, EN, FR, base severity, linked ISMS risks, impacts EN, impacts FR
FEARED = {
    "fin": [
        ("FE1", "BV-PAY", "A", "Payment processing stopped beyond the downtime the business can bear",
         "Traitement des paiements arrêté au-delà de l'arrêt supportable", 4, ["R01", "R09"],
         "Payments blocked, penalties from the partner bank, regulator asks questions",
         "Paiements bloqués, pénalités de la banque partenaire, questions de l'autorité de contrôle"),
        ("FE2", "BV-CARD", "C", "Card data stolen and resold", "Données de cartes volées et revendues", 4, ["R03"],
         "Card reissue costs, scheme fines, loss of PCI compliance", "Coûts de réémission des cartes, amendes des réseaux, perte de la conformité PCI"),
        ("FE3", "BV-PAY", "I", "Payment orders changed or created to divert money", "Ordres de paiement modifiés ou créés pour détourner de l'argent", 4,
         ["R02", "R07"], "Direct financial loss, customer complaints, report to the regulator",
         "Perte financière directe, plaintes clients, déclaration à l'autorité de contrôle"),
        ("FE4", "BV-CUST", "C", "Customer identity data leaked", "Fuite des données d'identité des clients", 3, ["R04"],
         "GDPR notification, identity fraud against customers, loss of trust",
         "Notification RGPD, usurpation d'identité des clients, perte de confiance"),
        ("FE5", "BV-RULES", "I", "Fraud rules switched off or tampered with", "Règles anti-fraude désactivées ou altérées", 3, ["R07"],
         "Fraud goes through unseen for days", "La fraude passe sans être vue pendant plusieurs jours"),
        ("FE6", "BV-REG", "I", "Regulatory report filed late or wrong", "Déclaration réglementaire déposée en retard ou erronée", 2, ["R10"],
         "Formal notice or sanction from the supervisor", "Mise en demeure ou sanction de l'autorité de contrôle"),
    ],
    "saas": [
        ("FE1", "BV-SVC", "A", "Service and API down for customers", "Service et API indisponibles pour les clients", 3, ["R01", "R09"],
         "Contract penalties, churn of key accounts", "Pénalités contractuelles, départ de clients clés"),
        ("FE2", "BV-MODEL", "C", "Trained model weights copied by a competitor", "Poids des modèles entraînés copiés par un concurrent", 4, ["R05"],
         "Loss of the main competitive edge and of investor confidence", "Perte du principal avantage concurrentiel et de la confiance des investisseurs"),
        ("FE3", "BV-DATA", "C", "Customer data or training data leaked", "Fuite de données clients ou de données d'entraînement", 4, ["R04", "R05"],
         "GDPR notification, enterprise customers leave, legal claims", "Notification RGPD, départ des clients grands comptes, réclamations"),
        ("FE4", "BV-MODEL", "I", "Model poisoned or altered, giving customers wrong results", "Modèle empoisonné ou altéré, qui donne de mauvais résultats aux clients", 3,
         ["R12"], "Wrong decisions at customers, liability, AI Act questions", "Mauvaises décisions chez les clients, responsabilité engagée, questions au titre de l'AI Act"),
        ("FE5", "BV-CODE", "I", "Malicious code slipped into a release", "Code malveillant glissé dans une version livrée", 4, ["R12"],
         "Customers compromised through our product", "Clients compromis à travers notre produit"),
        ("FE6", "BV-CODE", "C", "Source code stolen", "Code source volé", 2, ["R12"],
         "Flaws found faster by attackers, know-how copied", "Failles trouvées plus vite par les attaquants, savoir-faire copié"),
    ],
}

# Risk sources and target objectives (SR/OV): id, source EN, source FR, objective EN, objective FR, motivation, resources, activity (1-4)
SROV = {
    "fin": [
        ("SR1", "Organised cybercrime group", "Groupe cybercriminel organisé", "Steal card data to resell it", "Voler des données de cartes pour les revendre", 4, 3, 4),
        ("SR2", "Organised cybercrime group", "Groupe cybercriminel organisé", "Extort money with ransomware", "Extorquer de l'argent par rançongiciel", 4, 3, 4),
        ("SR3", "Fraud ring with an inside helper", "Réseau de fraude avec un complice interne", "Divert payments to mule accounts",
         "Détourner des paiements vers des comptes de mules", 4, 2, 3),
        ("SR4", "Malicious or bribed employee", "Salarié malveillant ou corrompu", "Sell customer data", "Revendre des données clients", 3, 2, 3),
        ("SR5", "Hacktivist", "Hacktiviste", "Take the service down to make a point", "Rendre le service indisponible pour se faire entendre", 1, 2, 2),
        ("SR6", "State-linked group", "Groupe lié à un État", "Watch payment flows", "Surveiller les flux de paiement", 1, 4, 1),
    ],
    "saas": [
        ("SR1", "Competitor or industrial spy", "Concurrent ou espion industriel", "Steal trained models and know-how",
         "Voler les modèles entraînés et le savoir-faire", 3, 3, 2),
        ("SR2", "Organised cybercrime group", "Groupe cybercriminel organisé", "Extort money with ransomware or a data leak",
         "Extorquer de l'argent par rançongiciel ou fuite de données", 4, 3, 4),
        ("SR3", "Supply chain attacker", "Attaquant de la chaîne d'approvisionnement", "Reach the company's customers through its product",
         "Atteindre les clients de l'entreprise à travers son produit", 3, 3, 3),
        ("SR4", "Departing employee", "Salarié sur le départ", "Take models and code to a new job", "Emporter modèles et code chez un nouvel employeur", 3, 2, 3),
        ("SR5", "Opportunistic attacker", "Attaquant opportuniste", "Use the cloud account to mine cryptocurrency",
         "Utiliser le compte cloud pour miner de la cryptomonnaie", 2, 1, 3),
    ],
}

# Sector stakeholders added to the suppliers and technology vendors:
# key, EN, FR, category, dependency, penetration, maturity, trust
SECTOR_PARTIES = {
    "fin": [("bank", "Partner bank", "Banque partenaire", "partner", 4, 3, 3, 3),
            ("schemes", "Card schemes and acquirer", "Réseaux de cartes et acquéreur", "partner", 4, 2, 4, 3),
            ("merchants", "Merchants connected by API", "Commerçants connectés par API", "customer", 3, 3, 2, 2)],
    "saas": [("tenants", "Enterprise customers with API access", "Clients grands comptes avec accès API", "customer", 2, 3, 2, 2),
             ("hubs", "Open-source model and dataset hubs", "Plateformes ouvertes de modèles et de jeux de données", "oss", 3, 2, 1, 2),
             ("labellers", "Data labelling contractors", "Prestataires d'annotation de données", "supplier", 2, 3, 2, 2)],
}
CATEGORY = {"supplier": ("Supplier", "Fournisseur"), "cloud": ("Cloud or technology vendor", "Fournisseur cloud ou éditeur"),
            "partner": ("Financial partner", "Partenaire financier"), "customer": ("Customer", "Client"), "oss": ("Open-source source", "Source open source")}

# Strategic scenarios: id, SR/OV id, EN, FR, feared events, stakeholder categories on the path ("direct" = no intermediary)
STRATEGIC = {
    "fin": [
        ("SS1", "SR1", "The group reaches the card data through a hosting supplier or an exposed remote access, then copies it out",
         "Le groupe atteint les données de cartes via un hébergeur ou un accès distant exposé, puis les exfiltre", ["FE2"], ["supplier", "cloud", "direct"]),
        ("SS2", "SR2", "The group gets in through an unpatched internet-facing device, then encrypts the payment systems and their backups",
         "Le groupe entre par un équipement exposé non corrigé, puis chiffre les systèmes de paiement et leurs sauvegardes", ["FE1"], ["cloud", "direct"]),
        ("SS3", "SR3", "The fraud ring recruits or tricks an employee to change payment orders and switch off fraud rules",
         "Le réseau recrute ou piège un salarié pour modifier des ordres de paiement et désactiver les règles anti-fraude", ["FE3", "FE5"], ["direct"]),
        ("SS4", "SR4", "An employee exports customer identity data and sells it", "Un salarié exporte les données d'identité des clients et les revend",
         ["FE4"], ["direct"]),
        ("SS5", "SR5", "Hacktivists flood the payment pages so customers cannot pay", "Des hacktivistes saturent les pages de paiement pour empêcher les clients de payer",
         ["FE1"], ["direct"]),
    ],
    "saas": [
        ("SS1", "SR1", "The competitor steals the model weights through a stolen cloud or code-repository account",
         "Le concurrent vole les poids des modèles via un compte cloud ou de dépôt de code dérobé", ["FE2", "FE6"], ["cloud", "direct"]),
        ("SS2", "SR2", "The group exploits a flaw in an internet-facing service, copies data, then threatens to publish it",
         "Le groupe exploite une faille d'un service exposé, copie des données puis menace de les publier", ["FE3", "FE1"], ["cloud", "direct"]),
        ("SS3", "SR3", "The attacker plants malicious code through the build pipeline or a poisoned open-source model, which reaches customers",
         "L'attaquant introduit du code malveillant par la chaîne d'intégration ou un modèle open source piégé, qui arrive chez les clients",
         ["FE5", "FE4"], ["oss", "cloud"]),
        ("SS4", "SR4", "A departing employee copies models and code to a personal account",
         "Un salarié sur le départ copie modèles et code vers un compte personnel", ["FE2", "FE6"], ["direct"]),
    ],
}

# Measures linked to ISO 27001 Annex A: key, EN, FR, controls, lowers likelihood, lowers severity
MEASURES = {
    "PATCH": ("Patch internet-facing systems within the threat-watch deadline and scan every week",
              "Corriger les systèmes exposés dans le délai fixé par la veille et scanner chaque semaine", ["A.8.8", "A.8.19"], 1, 0),
    "MFA": ("Multi-factor login on every remote, admin and cloud account", "Authentification multifacteur sur tout accès distant, administrateur et cloud",
            ["A.8.5", "A.5.17"], 1, 0),
    "BACKUP": ("Offline, unchangeable backups with a restore tested each quarter", "Sauvegardes hors ligne et non modifiables, restauration testée chaque trimestre",
               ["A.8.13", "A.5.30"], 0, 1),
    "EDR": ("Endpoint detection with alerts handled day and night", "Détection sur les postes et serveurs, alertes traitées jour et nuit", ["A.8.7", "A.8.16"], 1, 0),
    "SEGMENT": ("Isolate the card data zone and the admin access paths", "Isoler la zone des données de cartes et les chemins d'administration", ["A.8.22", "A.8.20"], 1, 0),
    "ENCRYPT": ("Encrypt card and customer data, with keys kept apart", "Chiffrer les données de cartes et clients, clés conservées à part", ["A.8.24"], 0, 1),
    "SUPPLIER": ("Security clauses, audit right and a yearly review for key suppliers", "Clauses de sécurité, droit d'audit et revue annuelle des fournisseurs clés",
                 ["A.5.19", "A.5.20", "A.5.22"], 1, 0),
    "FOUREYES": ("Two-person approval for payment changes and fraud rule changes", "Double validation des modifications de paiements et des règles anti-fraude",
                 ["A.5.3", "A.8.32"], 1, 0),
    "ACCESS": ("Least privilege and an access review every quarter", "Moindre privilège et revue des accès chaque trimestre", ["A.5.15", "A.5.18", "A.8.2"], 1, 0),
    "EXPORT": ("Block uploads to personal cloud storage and alert on large exports", "Bloquer l'envoi vers des espaces cloud personnels et alerter sur les gros exports",
               ["A.8.12", "A.8.16"], 1, 0),
    "LEAVER": ("Leaver process: access removed the same day, equipment returned", "Procédure de départ : accès retirés le jour même, matériel restitué",
               ["A.5.11", "A.6.5", "A.5.18"], 1, 0),
    "AWARE": ("Phishing awareness and a one-click report button", "Sensibilisation à l'hameçonnage et bouton de signalement en un clic", ["A.6.3"], 1, 0),
    "SECRETS": ("Secrets kept out of code, short-lived tokens, secret scanning", "Secrets hors du code, jetons de courte durée, détection de secrets", ["A.5.17", "A.8.4"], 1, 0),
    "BUILD": ("Signed builds; dependencies and outside models checked before release; protected branches",
              "Versions signées ; dépendances et modèles externes vérifiés avant livraison ; branches protégées", ["A.8.28", "A.8.32", "A.5.21"], 1, 1),
    "LOGS": ("Central logs of access to sensitive data and systems, with alerts", "Journaux centralisés des accès aux données et systèmes sensibles, avec alertes", ["A.8.15", "A.8.16"], 1, 0),
    "CLOUD": ("Cloud storage private by default and configuration checked automatically", "Stockage cloud privé par défaut et configuration vérifiée automatiquement",
              ["A.8.9", "A.5.23"], 1, 0),
    "DDOS": ("Anti-DDoS protection in front of the public pages and a tested fallback", "Protection anti-DDoS devant les pages publiques et solution de repli testée",
             ["A.8.20", "A.8.14"], 1, 0),
}

# Operational scenarios, one per strategic scenario: ss id, base likelihood, tags, ISMS risks, steps (phase, EN, FR, ATT&CK), measures
OPERATIONAL = {
    "fin": [
        ("SS1", 2, ["flaw"], ["R03", "R06"], [
            ("know", "Map staff, suppliers and exposed services from public sources", "Cartographier salariés, fournisseurs et services exposés à partir de sources publiques",
             ["T1593", "T1589"]),
            ("enter", "Phish a supplier administrator or abuse an exposed remote access", "Hameçonner un administrateur du fournisseur ou abuser d'un accès distant exposé",
             ["T1566", "T1199", "T1133"]),
            ("find", "Look for the databases and files that hold card data", "Chercher les bases et fichiers qui contiennent des données de cartes", ["T1083", "T1213"]),
            ("exploit", "Copy the card data out in small batches", "Exfiltrer les données de cartes par petits lots", ["T1041", "T1567"])],
         ["SEGMENT", "ENCRYPT", "SUPPLIER", "MFA", "PATCH"]),
        ("SS2", 3, ["flaw", "ransom"], ["R08", "R01", "R09"], [
            ("know", "Scan the internet for the VPN gateway and the public wiki", "Scanner Internet pour trouver la passerelle VPN et le wiki public", ["T1595"]),
            ("enter", "Exploit a known flaw in the internet-facing device", "Exploiter une faille connue de l'équipement exposé", ["T1190", "T1133"]),
            ("find", "Raise privileges and locate servers and backups", "Élever ses privilèges et repérer serveurs et sauvegardes", ["T1068", "T1087"]),
            ("exploit", "Delete backups, then encrypt the payment systems", "Supprimer les sauvegardes puis chiffrer les systèmes de paiement", ["T1490", "T1486"])],
         ["PATCH", "MFA", "BACKUP", "EDR"]),
        ("SS3", 2, ["phish"], ["R02", "R07"], [
            ("know", "Identify payment operations staff and their habits", "Identifier les salariés des opérations de paiement et leurs habitudes", ["T1589"]),
            ("enter", "Use a bribed insider or a phished account with valid credentials", "Utiliser un complice interne ou un compte hameçonné aux identifiants valides",
             ["T1078", "T1566"]),
            ("find", "Reach the payment back office and the fraud rule settings", "Atteindre le back-office de paiement et le paramétrage anti-fraude", ["T1213"]),
            ("exploit", "Change beneficiary details and switch off the rules that would catch it", "Modifier les bénéficiaires et désactiver les règles qui le détecteraient",
             ["T1565.001", "T1657"])],
         ["FOUREYES", "ACCESS", "AWARE", "LOGS"]),
        ("SS4", 2, [], ["R04", "R07"], [
            ("enter", "Use their own legitimate access", "Utiliser son propre accès légitime", ["T1078"]),
            ("find", "Query the customer database beyond what the job needs", "Interroger la base clients au-delà du besoin du poste", ["T1213"]),
            ("exploit", "Send the export to a personal cloud storage", "Envoyer l'export vers un stockage cloud personnel", ["T1567.002"])],
         ["ACCESS", "EXPORT", "LEAVER"]),
        ("SS5", 2, [], ["R09"], [
            ("know", "Find the public payment pages and their hosting", "Repérer les pages de paiement publiques et leur hébergement", ["T1595"]),
            ("exploit", "Flood the pages with traffic", "Saturer les pages de trafic", ["T1498", "T1499"])],
         ["DDOS"]),
    ],
    "saas": [
        ("SS1", 2, ["phish"], ["R02", "R05"], [
            ("know", "Find engineers and the tools they use from public profiles", "Repérer les ingénieurs et leurs outils via leurs profils publics", ["T1593", "T1589"]),
            ("enter", "Phish a cloud login or find a secret left in code", "Hameçonner un accès cloud ou trouver un secret laissé dans le code", ["T1566", "T1552.001"]),
            ("find", "List storage buckets and code repositories", "Lister les espaces de stockage et les dépôts de code", ["T1530", "T1213.003"]),
            ("exploit", "Copy the model weights to an outside cloud account", "Copier les poids des modèles vers un compte cloud extérieur", ["T1537"])],
         ["MFA", "SECRETS", "CLOUD", "LOGS"]),
        ("SS2", 3, ["flaw", "ransom"], ["R08", "R01", "R04"], [
            ("know", "Scan for internet-facing services such as the code platform", "Scanner les services exposés comme la plateforme de code", ["T1595"]),
            ("enter", "Exploit a known flaw in that service", "Exploiter une faille connue de ce service", ["T1190"]),
            ("find", "Raise privileges and reach the data stores", "Élever ses privilèges et atteindre les stockages de données", ["T1068", "T1530"]),
            ("exploit", "Copy the data out, then encrypt and demand a ransom", "Exfiltrer les données, puis chiffrer et réclamer une rançon", ["T1567", "T1486"])],
         ["PATCH", "MFA", "BACKUP", "CLOUD"]),
        ("SS3", 2, [], ["R12", "R06"], [
            ("know", "Study the public dependencies and the models the company reuses", "Étudier les dépendances publiques et les modèles que l'entreprise réutilise",
             ["T1593"]),
            ("enter", "Publish a poisoned package or model that the build pulls in", "Publier un paquet ou un modèle piégé que la chaîne d'intégration récupère", ["T1195.001", "T1195.002"]),
            ("find", "Run inside the build pipeline", "S'exécuter dans la chaîne d'intégration", ["T1059"]),
            ("exploit", "Ship the altered release or model to customers", "Livrer aux clients la version ou le modèle altéré", ["T1195.002", "T1565"])],
         ["BUILD", "SECRETS", "ACCESS"]),
        ("SS4", 3, [], ["R07"], [
            ("enter", "Use their own legitimate access", "Utiliser son propre accès légitime", ["T1078"]),
            ("find", "Pull the repositories and the model storage", "Récupérer les dépôts et le stockage des modèles", ["T1213.003", "T1530"]),
            ("exploit", "Upload them to a personal cloud storage", "Les envoyer vers un stockage cloud personnel", ["T1567.002"])],
         ["LEAVER", "EXPORT", "ACCESS", "LOGS"]),
    ],
}

# Role names used in the demo BIA files, shown in French in French documents
ROLES_FR = {"Head of Payments": "Responsable des paiements", "Head of Risk": "Responsable des risques", "CFO": "Directeur financier",
            "Head of Customer Care": "Responsable du service client", "Head of Compliance": "Responsable de la conformité", "HR Manager": "Responsable RH",
            "CTO": "Directeur technique", "CEO": "Dirigeant", "IT Lead": "Responsable informatique", "Security Officer": "Responsable sécurité",
            "CEO (acting security lead)": "Dirigeant (sécurité par intérim)"}

COUNTRY_FR = {"Belgium": "Belgique", "Germany": "Allemagne", "Ireland": "Irlande", "Netherlands": "Pays-Bas", "Spain": "Espagne", "Italy": "Italie",
              "Sweden": "Suède", "Poland": "Pologne", "Switzerland": "Suisse", "London": "Londres", "Frankfurt": "Francfort"}
