"""Document control block shared by policies and ISMS documents (ISO 27001 clause 7.5).

Every document says who owns it, who approves it, how it is classified and what it covers,
and stays a draft until a person approves it. The tool never marks a document approved.
"""


def lead(answers, fr):
    if answers.get("security_lead") == "yes":
        return "Responsable sécurité" if fr else "Security Officer"
    return "Dirigeant (sécurité par intérim)" if fr else "CEO (acting security lead)"


def header(title, company, doc_id, day, owner, covers, fr, fictional=False, version="0.1"):
    t = (lambda en, f: f if fr else en)
    lines = [f"# {title}", "",
             f"| {t('ID', 'Réf.')} | {t('Version', 'Version')} | {t('Status', 'Statut')} | {t('Date', 'Date')} | {t('Owner', 'Propriétaire')} | "
             f"{t('Approver', 'Approbateur')} | {t('Classification', 'Classification')} | {t('Covers', 'Couvre')} |",
             "|---|---|---|---|---|---|---|---|",
             f"| {doc_id} | {version} | {t('Draft', 'Projet')} | {day} | {owner} | {t('Management', 'Direction')} | "
             f"{t('Internal', 'Interne')} | {covers} |", "",
             f"**{company}**" + (" · " + t("fictional client (demo)", "client fictif (démonstration)") if fictional else ""), "",
             "> " + t("Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: "
                      "it becomes version 1.0 only after a person signs.",
                      "Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : "
                      "il ne devient la version 1.0 qu'après signature d'une personne."), ""]
    return lines


def history(day, owner, fr):
    t = (lambda en, f: f if fr else en)
    return ["", "## " + t("Version history", "Historique des versions"), "",
            f"| {t('Version', 'Version')} | {t('Date', 'Date')} | {t('Change', 'Modification')} | {t('By', 'Par')} |", "|---|---|---|---|",
            f"| 0.1 | {day} | {t('First draft from the assistant', 'Premier projet issu de l’assistant')} | {owner} |",
            f"| 1.0 | | {t('Approved by management', 'Approuvé par la direction')} | |"]
