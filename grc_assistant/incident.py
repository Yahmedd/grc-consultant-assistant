"""Incident clock: who must be told, and by when, once an incident is detected.

  assistant.py incident <slug> "2027-01-20 14:30" [--personal-data] [--major] [--exploited] [--fr]

--personal-data  personal data was affected (GDPR)
--major          the incident is significant (NIS2) or major (DORA classification)
--exploited      an actively exploited vulnerability in a product you sell (CRA)

Deadlines follow the texts as summarised here; the exact trigger (awareness, classification) and the
national procedure must be checked at the time. Writes output/incident_<date>.md.
"""
import json
from datetime import datetime, timedelta

from . import gap
from .intake import tr

H = 3600


# What each report should contain, in my own words from the texts (GDPR Art. 33-34, NIS2 Art. 23, DORA Art. 19,
# CRA Art. 14, AI Act Art. 73). A draft to complete, never sent by the tool.
_C = ["Company: {company}", "Contact person: ", "Detected on: {detected}"]
_CF = ["Entreprise : {company}", "Contact : ", "Détecté le : {detected}"]
REPORT = {
    "gdpr": {"en": _C + ["DPO contact: ", "What happened (nature of the breach): ", "Categories and approximate number of people affected: ",
                         "Categories and approximate number of records: ", "Likely consequences for the people: ", "Measures taken or planned: ",
                         "If late, reason for the delay: "],
             "fr": _CF + ["Contact du DPO : ", "Nature de la violation : ", "Catégories et nombre approximatif de personnes concernées : ",
                          "Catégories et nombre approximatif d'enregistrements : ", "Conséquences probables pour les personnes : ",
                          "Mesures prises ou prévues : ", "En cas de retard, motif : "]},
    "gdpr_people": {"en": ["Subject: Information about an incident affecting your data", "What happened, in plain words: ",
                           "What it may mean for you: ", "What we have done: ", "What you can do: ", "Who to contact: "],
                    "fr": ["Objet : Information sur un incident concernant vos données", "Ce qui s'est passé, simplement : ",
                           "Ce que cela peut avoir comme conséquences pour vous : ", "Ce que nous avons fait : ", "Ce que vous pouvez faire : ",
                           "Qui contacter : "]},
    "nis2_early": {"en": _C + ["Suspected malicious act? ", "Possible impact in other countries? ", "Short description: "],
                   "fr": _CF + ["Acte malveillant suspecté ? ", "Impact possible dans d'autres pays ? ", "Description courte : "]},
    "nis2_notif": {"en": _C + ["Update of the early warning: ", "First assessment (severity, impact): ", "Indicators of compromise: "],
                   "fr": _CF + ["Mise à jour de l'alerte précoce : ", "Première évaluation (gravité, impact) : ", "Indicateurs de compromission : "]},
    "nis2_final": {"en": _C + ["Detailed description: ", "Type of threat or root cause: ", "Measures applied and ongoing: ", "Impact in other countries: "],
                   "fr": _CF + ["Description détaillée : ", "Type de menace ou cause : ", "Mesures appliquées et en cours : ", "Impact dans d'autres pays : "]},
    "dora_initial": {"en": _C + ["Why it is classified as major (criteria met): ", "Services and functions affected: ", "Start time and status: ",
                                 "First impact on clients and counterparts: "],
                     "fr": _CF + ["Pourquoi l'incident est classé majeur (critères atteints) : ", "Services et fonctions touchés : ",
                                  "Heure de début et état : ", "Premier impact sur les clients et contreparties : "]},
    "dora_inter": {"en": _C + ["What changed since the initial notification: ", "Cause known so far: ", "Recovery actions and expected end: "],
                   "fr": _CF + ["Évolution depuis la notification initiale : ", "Cause connue à ce stade : ", "Actions de reprise et fin prévue : "]},
    "dora_final": {"en": _C + ["Root cause: ", "Actual impact (duration, clients, data, cost): ", "Measures taken and lessons learnt: "],
                   "fr": _CF + ["Cause racine : ", "Impact réel (durée, clients, données, coût) : ", "Mesures prises et enseignements : "]},
    "cra_early": {"en": _C + ["Product and version: ", "Actively exploited vulnerability, short description: ", "EU countries where the product is sold: "],
                  "fr": _CF + ["Produit et version : ", "Vulnérabilité activement exploitée, description courte : ", "Pays de l'UE où le produit est vendu : "]},
    "cra_notif": {"en": _C + ["How it is exploited: ", "Fixes or workarounds available: ", "Sensitivity of the information shared: "],
                  "fr": _CF + ["Mode d'exploitation : ", "Correctifs ou contournements disponibles : ", "Sensibilité des informations partagées : "]},
    "cra_final": {"en": _C + ["Description and severity: ", "Information on the attacker, if known: ", "Security update released (date, version): "],
                  "fr": _CF + ["Description et gravité : ", "Informations sur l'attaquant, si connues : ", "Mise à jour de sécurité publiée (date, version) : "]},
    "pci": {"en": _C + ["What happened and when: ", "Card data possibly exposed (type, approximate number): ", "Containment done: ",
                        "Forensic investigator contacted? "],
            "fr": _CF + ["Ce qui s'est passé et quand : ", "Données de cartes possiblement exposées (type, nombre approximatif) : ",
                         "Mesures de confinement : ", "Enquêteur forensique contacté ? "]},
    "ai": {"en": _C + ["AI system and its provider: ", "What happened and the harm: ", "Link between the AI system and the harm: ", "Corrective action: "],
           "fr": _CF + ["Système d'IA et son fournisseur : ", "Ce qui s'est passé et le dommage : ", "Lien entre le système d'IA et le dommage : ",
                        "Mesure corrective : "]},
    "national": {"en": _C + ["Short description: ", "Systems affected: ", "Measures taken: "],
                 "fr": _CF + ["Description courte : ", "Systèmes touchés : ", "Mesures prises : "]},
    "contract": {"en": _C + ["Contracts with a notification clause (customer, deadline): ", "Cyber insurance hotline and policy number: ",
                             "What we can share now: "],
                 "fr": _CF + ["Contrats avec clause de notification (client, délai) : ", "Assistance de l'assureur cyber et numéro de police : ",
                              "Ce que nous pouvons partager maintenant : "]},
}
# Official pages only (checked 2026-12-18). Elsewhere: the supervisor's own portal.
LINKS = {"CNIL": "https://www.cnil.fr/fr/notifier-une-violation-de-donnees-personnelles", "ANSSI": "https://www.cert.ssi.gouv.fr/contact/",
         "CERT-FR": "https://www.cert.ssi.gouv.fr/contact/", "ICO": "https://ico.org.uk/for-organisations/report-a-breach/"}


def _link(who):
    return next((u for k, u in LINKS.items() if k in (who or "")), "")



def clocks(prof, lang="en", personal=True, major=True, exploited=True):
    keys = {x["key"]: x for x in prof["applies"]}
    ai = prof["answers"].get("ai", "none")
    fr = lang == "fr"
    reg = lambda k, d="": tr(keys[k]["regulator"], lang) if k in keys and keys[k]["regulator"] else d
    out = []

    def add(fw, who, what, secs, note="", cond="always", kind="contract"):
        out.append({"fw": fw, "who": who, "what": what, "secs": secs, "note": note, "cond": cond, "kind": kind,
                    "fields": REPORT[kind]["fr" if fr else "en"], "link": _link(who)})
    if personal and ("gdpr" in keys or "ukgdpr" in keys):
        k = "gdpr" if "gdpr" in keys else "ukgdpr"
        add("RGPD" if fr else "GDPR", reg(k), "Notification de la violation de données" if fr else "Personal data breach notification", 72 * H,
            "Sauf si la violation est peu susceptible d'engendrer un risque" if fr else "Unless the breach is unlikely to result in a risk", "personal", "gdpr")
        add("RGPD" if fr else "GDPR", "Personnes concernées" if fr else "People affected", "Information des personnes" if fr else "Tell the people affected", None,
            "Dans les meilleurs délais si le risque est élevé" if fr else "Without undue delay if the risk to them is high", "personal", "gdpr_people")
    if major and "nis2" in keys:
        r = reg("nis2", "CSIRT")
        add("NIS2", r, "Alerte précoce" if fr else "Early warning", 24 * H, "", "major", "nis2_early")
        add("NIS2", r, "Notification d'incident" if fr else "Incident notification", 72 * H, "", "major", "nis2_notif")
        add("NIS2", r, "Rapport final" if fr else "Final report", (72 + 30 * 24) * H, "1 mois après la notification" if fr else "1 month after the notification", "major", "nis2_final")
    if major and "dora" in keys:
        r = reg("dora")
        add("DORA", r, "Notification initiale" if fr else "Initial notification", 24 * H,
            "4 h après la classification comme majeur, au plus tard 24 h après la détection" if fr else "4h after classifying it as major, at the latest 24h after detection", "major", "dora_initial")
        add("DORA", r, "Rapport intermédiaire" if fr else "Intermediate report", 96 * H, "72 h après la notification initiale" if fr else "72h after the initial notification", "major", "dora_inter")
        add("DORA", r, "Rapport final" if fr else "Final report", (96 + 30 * 24) * H, "1 mois après le dernier rapport intermédiaire" if fr else "1 month after the last intermediate report", "major", "dora_final")
    if "dora_tp" in keys:
        add("DORA", "Clients financiers" if fr else "Financial customers", "Prévenir vos clients financiers" if fr else "Inform your financial customers", None,
            "Selon les délais de vos contrats (souvent quelques heures)" if fr else "As your contracts require (often within hours)", "always", "contract")
    if exploited and "cra" in keys:
        add("CRA", "CSIRT + ENISA", "Alerte précoce" if fr else "Early warning", 24 * H, "", "exploited", "cra_early")
        add("CRA", "CSIRT + ENISA", "Notification" if fr else "Notification", 72 * H, "", "exploited", "cra_notif")
        add("CRA", "CSIRT + ENISA", "Rapport final" if fr else "Final report", None,
            "14 jours après la mise à disposition du correctif" if fr else "14 days after a fix is available", "exploited", "cra_final")
    if "pci" in keys:
        add("PCI DSS", reg("pci"), "Prévenir la banque acquéreuse" if fr else "Inform your acquiring bank", 0,
            "Si des données de cartes sont touchées : immédiatement, selon les règles des réseaux" if fr
            else "If card data is involved: immediately, per card brand rules", "always", "pci")
    if "aiact" in keys and ai in ("deploy", "develop"):
        add("AI Act", reg("aiact"), "Incident grave sur un système à haut risque" if fr else "Serious incident on a high-risk AI system", 15 * 24 * H,
            "2 jours si grave et étendu, 10 jours en cas de décès" if fr else "2 days if widespread, 10 days if someone died", "always", "ai")
    if "tn_cyber" in keys:
        add("Tunisie" if fr else "Tunisia", "ANCS", "Déclarer l'incident" if fr else "Report the incident", None, "Sans délai, à confirmer" if fr else "Without delay, to confirm", "always", "national")
    add("Contrats" if fr else "Contracts", "Clients et assureur" if fr else "Customers and insurer", "Vérifier les délais contractuels" if fr else "Check contract and insurance deadlines", None,
        "Clauses de notification clients, police cyber" if fr else "Customer notification clauses, cyber insurance policy")
    return out


def _fmt(secs, fr):
    if secs is None:
        return "-"
    if secs == 0:
        return "immédiat" if fr else "now"
    h = secs // H
    return f"{h} h" if h <= 72 or h % 24 else (f"{h // 24} j" if fr else f"{h // 24} days")


def run(ws, when=None, lang=None, personal=False, major=False, exploited=False):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    prof = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8"))
    t0 = datetime.strptime(when, "%Y-%m-%d %H:%M") if when else datetime.now().replace(second=0, microsecond=0)
    cs = clocks(prof, lang, personal, major, exploited)
    cs.sort(key=lambda c: (c["secs"] is None, c["secs"] or 0))
    md = [f"# {'Horloge incident' if fr else 'Incident clock'}{' :' if fr else ':'} {ws.name}", "",
          (f"Détection : **{t0:%Y-%m-%d %H:%M}**. " if fr else f"Detected: **{t0:%Y-%m-%d %H:%M}**. ") +
          ("Données personnelles : " if fr else "Personal data: ") + ("oui" if fr and personal else "non" if fr else "yes" if personal else "no") +
          (" · Majeur/important : " if fr else " · Major/significant: ") + ("oui" if fr and major else "non" if fr else "yes" if major else "no"), "",
          f"| {'Échéance' if fr else 'Deadline'} | {'Délai' if fr else 'Within'} | {'Référentiel' if fr else 'Framework'} | {'Qui' if fr else 'Who'} | {'Quoi' if fr else 'What'} | {'Note' if fr else 'Note'} |",
          "|---|---|---|---|---|---|"]
    for c in cs:
        due = (t0 + timedelta(seconds=c["secs"])).strftime("%Y-%m-%d %H:%M") if c["secs"] is not None else "-"
        md.append(f"| **{due}** | {_fmt(c['secs'], fr)} | {c['fw']} | {c['who']} | {c['what']} | {c['note']} |")
    md += ["", "> " + ("Vérifier le déclencheur exact (prise de connaissance, classification) et la procédure nationale au moment de l'incident."
                       if fr else "Check the exact trigger (awareness, classification) and the national procedure at the time of the incident.")]
    md += ["", "## " + ("Brouillons de rapports" if fr else "Report drafts"), "",
           "_" + ("Brouillons à compléter et à envoyer vous-même par le canal officiel. L'outil n'envoie rien." if fr
                  else "Drafts to complete and send yourself through the official channel. The tool sends nothing.") + "_"]
    for c in cs:
        md += ["", f"### {c['fw']} · {c['what']} → {c['who']}"]
        if c["link"]:
            md.append(("Page officielle : " if fr else "Official page: ") + c["link"])
        md += ["", "```"] + [f.format(company=ws.name, detected=f"{t0:%Y-%m-%d %H:%M}") for f in c["fields"]] + ["```"]
    path = ws.output / f"incident_{t0:%Y%m%d_%H%M}{gap._sfx(lang)}.md"
    path.write_text("\n".join(md) + "\n", encoding="utf-8")
    first = next((c for c in cs if c["secs"] is not None), None)
    lines = [f"{ws.label}: {len(cs)} notifications. Written: output/{path.name}"]
    for c in cs:
        due = (t0 + timedelta(seconds=c["secs"])).strftime("%Y-%m-%d %H:%M") if c["secs"] is not None else "          -     "
        lines.append(f"  {due}  {c['fw']:8} {c['what']}  ->  {c['who']}")
    if first:
        lines.insert(1, ("  Première échéance : " if fr else "  First deadline: ") + first["what"])
    return "\n".join(lines)
