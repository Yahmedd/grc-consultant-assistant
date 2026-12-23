"""Draft policies from the client profile, in English or French.

  assistant.py policy <slug> list
  assistant.py policy <slug> <type> [--fr] [--polish]

The draft is built from my own templates and the client's answers (regulators, incident deadlines,
suppliers, AI use). --polish asks a local model (Ollama on 127.0.0.1 only) to improve the wording;
it must keep every heading, name, number and deadline, and the result is saved next to the draft
for human review. Nothing is sent to a cloud service.
"""
import json
import urllib.request
from datetime import date

from . import gap
from .incident import _fmt, clocks
from .intake import tr

TYPES = {
    "security": ("Information security policy", "Politique de sécurité des systèmes d'information (PSSI)"),
    "access": ("Access control policy", "Politique de contrôle d'accès"),
    "incident": ("Incident response procedure", "Procédure de gestion des incidents"),
    "supplier": ("Supplier security policy", "Politique de sécurité des fournisseurs"),
    "ai": ("AI use policy", "Politique d'usage de l'IA"),
    "privacy": ("Data protection policy", "Politique de protection des données"),
}

T = {"en": {}, "fr": {}}
T["en"]["security"] = """## 1. Purpose
{company} protects the information it holds for its customers, staff and partners. This policy sets the rules every person working for {company} follows.

## 2. Scope
All staff, contractors and systems of {company}, including cloud services ({hosting}).

## 3. Commitments of management
- Security objectives are set every year and reviewed in the management review.
- The security lead has the time, budget and authority to apply this policy.
- {company} meets the obligations that apply to it: {law}.
- Customer requirements are met as agreed: {contract}.

## 4. Rules for everyone
- Use only accounts assigned to you, with multi-factor authentication where offered.
- Report any suspected incident at once to the security lead.
- Classify information (public, internal, confidential) and handle it accordingly.
- Complete security awareness training every year.

## 5. Risk management
Risks are assessed at least once a year and after any major change, using one likelihood and impact scale. Each risk has an owner and a treatment decision.

## 6. Review
This policy is approved by management, reviewed every year and after any major incident. Breaches of this policy may lead to disciplinary action.
"""
T["fr"]["security"] = """## 1. Objet
{company} protège les informations qui lui sont confiées par ses clients, salariés et partenaires. Cette politique fixe les règles que chaque personne travaillant pour {company} applique.

## 2. Périmètre
L'ensemble des salariés, prestataires et systèmes de {company}, y compris les services cloud ({hosting}).

## 3. Engagements de la direction
- Les objectifs de sécurité sont fixés chaque année et revus en revue de direction.
- Le responsable sécurité dispose du temps, du budget et de l'autorité nécessaires.
- {company} respecte les obligations qui s'imposent à elle : {law}.
- Les exigences des clients sont respectées comme convenu : {contract}.

## 4. Règles pour tous
- N'utiliser que les comptes qui vous sont attribués, avec authentification multifacteur quand elle existe.
- Signaler immédiatement tout incident suspecté au responsable sécurité.
- Classer l'information (publique, interne, confidentielle) et la traiter en conséquence.
- Suivre la sensibilisation à la sécurité chaque année.

## 5. Gestion des risques
Les risques sont appréciés au moins une fois par an et après tout changement majeur, avec une seule échelle de vraisemblance et d'impact. Chaque risque a un propriétaire et une décision de traitement.

## 6. Revue
Cette politique est approuvée par la direction, revue chaque année et après tout incident majeur. Son non-respect peut entraîner des sanctions disciplinaires.
"""
T["en"]["access"] = """## 1. Principles
Access is given on need to know and least privilege. Every account belongs to one named person.

## 2. Joiners, movers, leavers
- Access is requested by the manager and approved by the system owner.
- On a change of role, access no longer needed is removed within 5 working days.
- On departure, all access is removed on the last day.

## 3. Authentication
- Multi-factor authentication is mandatory for administrators, remote access and cloud consoles ({hosting}).
- Passwords: at least 14 characters, no reuse, stored in the company password manager.

## 4. Privileged access
Administrator rights are limited to named people, used only for admin tasks, and logged.

## 5. Reviews
Owners review access every 6 months (every 3 months for administrators) and record what was removed.
"""
T["fr"]["access"] = """## 1. Principes
Les accès sont attribués selon le besoin d'en connaître et le moindre privilège. Chaque compte appartient à une personne nommée.

## 2. Arrivées, mobilités, départs
- L'accès est demandé par le manager et validé par le propriétaire du système.
- En cas de changement de poste, les accès devenus inutiles sont retirés sous 5 jours ouvrés.
- En cas de départ, tous les accès sont retirés le dernier jour.

## 3. Authentification
- L'authentification multifacteur est obligatoire pour les administrateurs, les accès distants et les consoles cloud ({hosting}).
- Mots de passe : au moins 14 caractères, pas de réutilisation, conservés dans le gestionnaire de mots de passe de l'entreprise.

## 4. Accès à privilèges
Les droits administrateur sont limités à des personnes nommées, utilisés uniquement pour l'administration et journalisés.

## 5. Revues
Les propriétaires revoient les accès tous les 6 mois (tous les 3 mois pour les administrateurs) et consignent les retraits.
"""
T["en"]["incident"] = """## 1. What to report
Any event that may harm the confidentiality, integrity or availability of information: phishing clicked, lost laptop, unusual access, data sent to the wrong person, outage.

## 2. First hour
1. Report to the security lead by phone and email. Do not delete anything.
2. The security lead records the time of detection and opens an entry in the incident log.
3. Contain: isolate the affected device or account, keep logs.

## 3. Severity
- Low: no data affected, no service impact.
- Medium: limited data or service impact.
- High: personal data affected, customer impact or a service down for more than 4 hours. Management is informed at once.

## 4. Who must be told, and by when
Counted from detection. Check the exact trigger with the security lead.

{clock}

## 5. After the incident
Within 10 working days: root cause, actions, lessons learned, and an update of the risk register.
"""
T["fr"]["incident"] = """## 1. Que signaler
Tout événement pouvant nuire à la confidentialité, l'intégrité ou la disponibilité de l'information : clic sur un hameçonnage, ordinateur perdu, accès inhabituel, données envoyées à la mauvaise personne, panne.

## 2. Première heure
1. Prévenir le responsable sécurité par téléphone et par e-mail. Ne rien supprimer.
2. Le responsable sécurité note l'heure de détection et ouvre une fiche dans le registre des incidents.
3. Contenir : isoler le poste ou le compte touché, conserver les journaux.

## 3. Gravité
- Faible : aucune donnée touchée, pas d'impact sur le service.
- Moyenne : impact limité sur les données ou le service.
- Élevée : données personnelles touchées, impact client ou service arrêté plus de 4 heures. La direction est prévenue immédiatement.

## 4. Qui prévenir, et dans quel délai
À compter de la détection. Vérifier le déclencheur exact avec le responsable sécurité.

{clock}

## 5. Après l'incident
Sous 10 jours ouvrés : cause, actions, enseignements, et mise à jour du registre des risques.
"""
T["en"]["supplier"] = """## 1. Scope
Every supplier that accesses {company}'s information or systems. Critical suppliers today: {suppliers}.

## 2. Before signing
- Rank the supplier: tier 1 (critical data or service), tier 2, tier 3.
- Tier 1 and 2: security questionnaire and evidence (certificate, SOC 2 report or audit).
- Contracts include confidentiality, security measures, incident notification, audit rights and exit terms.{dora_clause}

## 3. During the contract
Tier 1 suppliers are reviewed every year, tier 2 every two years. Risks found go into the supplier risk register.

## 4. End of contract
Access is removed and data is returned or deleted, with written confirmation.
"""
T["fr"]["supplier"] = """## 1. Périmètre
Tout fournisseur qui accède aux informations ou aux systèmes de {company}. Fournisseurs critiques aujourd'hui : {suppliers}.

## 2. Avant signature
- Classer le fournisseur : niveau 1 (données ou service critiques), niveau 2, niveau 3.
- Niveaux 1 et 2 : questionnaire de sécurité et preuves (certificat, rapport SOC 2 ou audit).
- Les contrats prévoient confidentialité, mesures de sécurité, notification des incidents, droit d'audit et réversibilité.{dora_clause}

## 3. Pendant le contrat
Les fournisseurs de niveau 1 sont revus chaque année, ceux de niveau 2 tous les deux ans. Les risques identifiés vont dans le registre des risques fournisseurs.

## 4. Fin de contrat
Les accès sont retirés et les données restituées ou supprimées, avec confirmation écrite.
"""
T["en"]["ai"] = """## 1. Purpose
AI tools help {company} work faster. This policy keeps their use safe and compliant with the EU AI Act.

## 2. Allowed tools
Only tools on the approved list, with company accounts. New tools are approved by the security lead.

## 3. Never enter into an AI tool
- Customer data, personal data, passwords, keys or source code marked confidential.
- Anything under a confidentiality agreement.

## 4. Human review
A person checks every AI output before it is sent to a customer or used in a decision about a person.

## 5. AI literacy
Staff who use AI receive training on its limits, errors and risks (AI Act, Art. 4). Records are kept.

## 6. AI in our products
{ai_product}
"""
T["fr"]["ai"] = """## 1. Objet
Les outils d'IA aident {company} à travailler plus vite. Cette politique encadre leur usage pour qu'il reste sûr et conforme au règlement européen sur l'IA.

## 2. Outils autorisés
Uniquement les outils de la liste validée, avec des comptes de l'entreprise. Tout nouvel outil est validé par le responsable sécurité.

## 3. Ne jamais saisir dans un outil d'IA
- Données clients, données personnelles, mots de passe, clés ou code source confidentiel.
- Tout ce qui relève d'un accord de confidentialité.

## 4. Relecture humaine
Une personne vérifie chaque résultat de l'IA avant de l'envoyer à un client ou de l'utiliser pour une décision concernant une personne.

## 5. Maîtrise de l'IA
Les équipes qui utilisent l'IA sont formées à ses limites, erreurs et risques (AI Act, art. 4). Les preuves sont conservées.

## 6. L'IA dans nos produits
{ai_product}
"""
T["en"]["privacy"] = """## 1. Principles
{company} processes personal data lawfully, for clear purposes, keeps only what is needed, keeps it accurate and deletes it when no longer needed.

## 2. Record of processing
Every processing is listed with its purpose, legal basis, data, recipients and retention. The record is updated before any new processing starts.

## 3. Rights of individuals
Requests (access, correction, deletion, objection) are answered within one month.

## 4. New projects
High-risk processing gets an impact assessment (DPIA) before it starts.

## 5. Processors and transfers
Processors sign a contract with the required clauses. Transfers outside the EU use a valid tool (adequacy decision or standard clauses).

## 6. Breaches
Personal data breaches are notified to {dpa} within 72 hours when required, and to the people affected when the risk to them is high.
"""
T["fr"]["privacy"] = """## 1. Principes
{company} traite les données personnelles de manière licite, pour des finalités claires, ne garde que le nécessaire, les tient exactes et les supprime quand elles ne sont plus utiles.

## 2. Registre des traitements
Chaque traitement est inscrit avec sa finalité, sa base légale, les données, les destinataires et la durée de conservation. Le registre est mis à jour avant tout nouveau traitement.

## 3. Droits des personnes
Les demandes (accès, rectification, effacement, opposition) reçoivent une réponse sous un mois.

## 4. Nouveaux projets
Tout traitement à risque élevé fait l'objet d'une analyse d'impact (AIPD) avant son lancement.

## 5. Sous-traitants et transferts
Les sous-traitants signent un contrat avec les clauses requises. Les transferts hors UE reposent sur un outil valable (décision d'adéquation ou clauses types).

## 6. Violations
Les violations de données personnelles sont notifiées à {dpa} sous 72 heures lorsque c'est requis, et aux personnes concernées si le risque pour elles est élevé.
"""


def _fields(ws, prof, lang):
    fr = lang == "fr"
    a, ap = prof["answers"], prof["applies"]
    keys = {x["key"]: x for x in ap}
    names = lambda kind: ", ".join(tr(x["name"], lang) for x in ap if x["type"] == kind) or ("aucune" if fr else "none")
    cs = sorted((c for c in clocks(prof, lang) if c["secs"] is not None), key=lambda c: c["secs"])
    head = "| Délai | Qui | Quoi | Note |" if fr else "| Within | Who | What | Note |"
    clock = "\n".join([head, "|---|---|---|---|"] + [f"| {_fmt(c['secs'], fr)} | {c['who']} | {c['fw']} : {c['what']} | {c['note']} |"
                                                     if fr else f"| {_fmt(c['secs'], fr)} | {c['who']} | {c['fw']}: {c['what']} | {c['note']} |" for c in cs])
    ai = a.get("ai", "none")
    ai_product = {
        "develop": ("Nous développons nos propres modèles : chaque système est inventorié, classé selon l'AI Act et suit une analyse d'impact avant sa mise en service."
                    if fr else "We build our own models: each system is listed, classified under the AI Act and has an impact assessment before release."),
        "deploy": ("Nos produits utilisent des modèles de fournisseurs : chaque système est inventorié, classé selon l'AI Act et nos clients sont informés quand ils interagissent avec une IA."
                   if fr else "Our products use vendor models: each system is listed, classified under the AI Act, and customers are told when they interact with AI."),
    }.get(ai, "Sans objet aujourd'hui." if fr else "Not applicable today.")
    dora = ""
    if "dora" in keys or "dora_tp" in keys:
        dora = ("\n- Contrats TIC des fonctions critiques : clauses DORA (art. 30), inscription au registre d'information, plan de sortie testé."
                if fr else "\n- ICT contracts for critical functions: DORA clauses (Art. 30), entry in the register of information, tested exit plan.")
    return {"company": ws.name, "hosting": a.get("hosting") or ("à préciser" if fr else "to be listed"),
            "law": names("law"), "contract": names("contract"), "clock": clock,
            "suppliers": a.get("key_suppliers") or ("à préciser" if fr else "to be listed"),
            "dora_clause": dora, "ai_product": ai_product,
            "dpa": tr(keys.get("gdpr", keys.get("ukgdpr", {"regulator": ""}))["regulator"], lang) or ("l'autorité de protection des données" if fr else "the data protection authority")}


def _polish(text, lang, model):
    prompt = ("Réécris cette politique en français clair et professionnel. Garde exactement les titres, les noms, les chiffres, les délais et les tableaux. "
              "N'ajoute aucune obligation. Réponds uniquement avec le texte.\n\n" if lang == "fr" else
              "Rewrite this policy in clear, professional English. Keep every heading, name, number, deadline and table exactly. "
              "Do not add any obligation. Reply with the text only.\n\n") + text
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", method="POST",
                                 data=json.dumps({"model": model, "prompt": prompt, "stream": False,
                                                  "think": False, "options": {"num_ctx": 8192}}).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        res = json.loads(r.read())
    out = res["response"].strip()
    if not out or res.get("done_reason") == "length":
        raise ValueError("empty or cut-off answer")
    return out


# What each policy covers, and the record an auditor will ask for to see that it is applied (my own wording).
PROOF = {
    "security": [("5.2, A.5.1", "Signed policy, date it was shared with staff", "Politique signée, date de diffusion aux salariés"),
                 ("5.3, A.5.2", "Named security lead and roles table", "Responsable sécurité nommé et tableau des rôles"),
                 ("6.2", "Objectives with this year's measured results", "Objectifs avec les résultats mesurés de l'année"),
                 ("9.3", "Minutes of the yearly management review", "Compte rendu de la revue de direction annuelle")],
    "access": [("A.5.15, A.5.18", "Access requests approved by the manager, leaver checklist", "Demandes d'accès validées par le manager, check-list de départ"),
               ("A.5.18", "Access review every 6 months, signed by system owners", "Revue des accès tous les 6 mois, signée par les propriétaires"),
               ("A.8.2", "List of admin accounts and who approved them", "Liste des comptes administrateurs et de qui les a validés"),
               ("A.8.5", "MFA report from the identity tool", "Rapport MFA de l'outil d'identité")],
    "incident": [("A.5.24, A.5.26", "Incident log with times, decisions and closure", "Registre des incidents avec heures, décisions et clôture"),
                 ("A.5.25", "Classification record for each event (incident or not)", "Trace de qualification de chaque événement (incident ou non)"),
                 ("A.5.27", "Lessons learnt after each major incident", "Retour d'expérience après chaque incident majeur"),
                 ("A.6.8", "Proof staff know how to report (training, test)", "Preuve que les salariés savent signaler (formation, test)")],
    "supplier": [("A.5.19, A.5.20", "Supplier list with tier and signed security clauses", "Liste des fournisseurs avec niveau et clauses de sécurité signées"),
                 ("A.5.22", "Yearly review of key suppliers (questionnaire, certificate)", "Revue annuelle des fournisseurs clés (questionnaire, certificat)"),
                 ("A.5.21", "Supplier incident contacts, tested", "Contacts incident des fournisseurs, testés")],
    "ai": [("A.5.10", "Approved AI tools list", "Liste des outils d'IA autorisés"),
           ("A.6.3", "AI use training attendance (AI Act Art. 4)", "Présence à la formation sur l'usage de l'IA (RIA art. 4)"),
           ("A.5.12", "Rule on which data may go into AI tools, and checks", "Règle sur les données autorisées dans l'IA, et contrôles")],
    "privacy": [("A.5.34", "Record of processing (GDPR Art. 30)", "Registre des traitements (RGPD art. 30)"),
                ("A.5.34", "Breach log, including breaches not notified", "Registre des violations, y compris non notifiées"),
                ("A.5.33", "Retention periods applied (deletion records)", "Durées de conservation appliquées (traces de suppression)")],
}


def run(ws, kind=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    if not kind or kind == "list":
        return "Policy types: " + ", ".join(f"{k} ({v[1] if fr else v[0]})" for k, v in TYPES.items())
    if kind == "all":
        return "\n".join(run(ws, k, lang, *flags) for k in TYPES)
    if kind not in TYPES:
        raise SystemExit(f"Unknown policy '{kind}'. Use one of: {', '.join(TYPES)} or all")
    prof = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8"))
    title = TYPES[kind][1 if fr else 0]
    from . import docmeta
    day = date.today().isoformat()
    owner = docmeta.lead(prof["answers"], fr)
    covers = ", ".join(dict.fromkeys(x.strip() for c, _, _ in PROOF[kind] for x in c.split(",")))
    head = docmeta.header(title, ws.name, f"POL-{list(TYPES).index(kind) + 1:02d}", day, owner, covers, fr, ws.fictional)
    tail = ["", "## " + ("Ce que l'auditeur demandera" if fr else "What the auditor will ask to see"), "",
            f"| {'Exigence' if fr else 'Requirement'} | {'Preuve attendue' if fr else 'Expected proof'} |", "|---|---|"]
    tail += [f"| {c} | {f if fr else e} |" for c, e, f in PROOF[kind]]
    text = "\n".join(head) + T[lang][kind].format(**_fields(ws, prof, lang)).rstrip() + "\n" + "\n".join(tail + docmeta.history(day, owner, fr)) + "\n"
    folder = ws.output / "policies"
    folder.mkdir(exist_ok=True)
    path = folder / f"{kind}{gap._sfx(lang)}.md"
    path.write_text(text, encoding="utf-8")
    msg = f"{ws.label}: {title} written to output/policies/{path.name}"
    if "--polish" in flags:
        model = ws.meta.get("local_model", "qwen3.5:4b")
        try:
            polished = _polish(text, lang, model)
            (folder / f"{kind}{gap._sfx(lang)}_polished.md").write_text(polished + "\n", encoding="utf-8")
            msg += f"; polished by {model} (local) in {kind}{gap._sfx(lang)}_polished.md, compare before use"
        except ValueError:
            msg += f"; --polish skipped: {model} gave an empty or cut-off answer"
        except OSError:
            msg += "; --polish skipped: Ollama is not running on 127.0.0.1:11434"
    return msg
