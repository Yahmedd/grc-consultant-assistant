"""Continuity strategies, business continuity plan (PCA), IT recovery plan (PRA) and crisis cell, built from the BIA."""

STRAT = {  # tier: (EN, FR)
    1: ("Standby that takes over within hours: a second site or region kept in sync, failover tested twice a year, plus the manual workaround",
        "Secours qui reprend en quelques heures : second site ou région synchronisé, bascule testée deux fois par an, plus le mode dégradé manuel"),
    2: ("Warm standby: environment rebuilt from code and recent backups in under a day, restore tested every quarter",
        "Secours tiède : environnement reconstruit à partir du code et de sauvegardes récentes en moins d'une journée, restauration testée chaque trimestre"),
    3: ("Restore from backups into a new environment, restore tested once a year", "Restauration des sauvegardes dans un nouvel environnement, testée une fois par an"),
    4: ("Manual workaround, restore when convenient", "Mode dégradé manuel, restauration quand c'est possible"),
}


def hrs(x, fr=False):
    if x < 1:
        return f"{x * 60:g} min"
    if x >= 48 and x % 24 == 0:
        return f"{x / 24:g} {'jours' if fr else 'days'}"
    return f"{x:g} h"


def _tbl(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows]


def strategies(acts, sysl, gaps, fr):
    t = lambda en, f_: f_ if fr else en
    body = [t("The recovery approach follows how long each activity can stop. Faster recovery costs more, so it is kept for the activities that need it.",
              "La façon de reprendre dépend du temps d'arrêt que chaque activité supporte. Reprendre vite coûte plus cher : on le réserve aux activités qui en ont besoin."), ""]
    body += _tbl([t("Tier", "Niveau"), t("Can stop for", "Arrêt supportable"), t("Activities", "Activités"), t("Strategy", "Stratégie")],
                 [[f"T{k}", {1: "≤ 4 h", 2: "≤ 24 h", 3: "≤ 72 h", 4: "> 72 h"}[k], ", ".join(a["name"] for a in acts if a["tier"] == k) or "-", STRAT[k][1 if fr else 0]]
                  for k in (1, 2, 3, 4) if any(a["tier"] == k for a in acts)])
    body += ["", "## " + t("Gaps to close", "Écarts à combler"), ""]
    body += _tbl([t("Item", "Élément"), t("Gap", "Écart")], gaps) if gaps else [t("No gap found.", "Aucun écart relevé.")]
    return body


def pca(acts, clocks, fr):
    t = lambda en, f_: f_ if fr else en
    body = ["## " + t("1. When to activate the plan", "1. Quand déclencher le plan"), "",
            t("- A tier 1 activity has been stopped for more than one hour, or will clearly stay down beyond its recovery target",
              "- Une activité de niveau 1 est arrêtée depuis plus d'une heure, ou restera clairement arrêtée au-delà de son objectif de reprise"),
            t("- Loss of a site, a hosting region or a key supplier", "- Perte d'un site, d'une région d'hébergement ou d'un fournisseur clé"),
            t("- A cyberattack is declared under the incident procedure (POL-03)", "- Une cyberattaque est déclarée selon la procédure incidents (POL-03)"),
            t("The crisis lead decides, after a call with the crisis cell (BCM-05). The decision and its time go in the decision log.",
              "Le pilote de crise décide après un point avec la cellule de crise (BCM-05). La décision et l'heure sont notées dans le journal de décisions."), "",
            "## " + t("2. Recovery order", "2. Ordre de reprise"), ""]
    body += _tbl([t("Tier", "Niveau"), t("Activity", "Activité"), t("Back within", "Reprise sous"), t("Data loss accepted", "Perte de données acceptée"),
                  t("Degraded mode", "Mode dégradé"), t("Owner", "Responsable"), t("Minimum staff", "Effectif minimum")],
                 [[f"T{a['tier']}", a["name"], hrs(a["rto"], fr), hrs(a["rpo"], fr), a["workaround"], a["owner"],
                   a["min_staff"] or t("[TO COMPLETE]", "[À COMPLÉTER]")] for a in acts])
    body += ["", "## " + t("3. Who must be told, and by when", "3. Qui prévenir, et dans quel délai"), "",
             t("Staff first, then customers and partners affected, then the authorities below when the event is also a reportable incident.",
               "D'abord le personnel, puis les clients et partenaires concernés, puis les autorités ci-dessous si l'événement est aussi un incident à déclarer."), ""]
    if clocks:
        body += _tbl([t("Framework", "Référentiel"), t("Who", "Destinataire"), t("What", "Quoi"), t("Deadline", "Délai")],
                     [[c["fw"], c["who"], c["what"], hrs(c["secs"] / 3600, fr) if c.get("secs") else (c.get("note") or t("As the contract says", "Selon le contrat"))] for c in clocks])
    body += ["", "## " + t("4. Back to normal", "4. Retour à la normale"), "",
             t("- Every activity is back within its target, data is checked against the last good copy, and the crisis lead closes the crisis",
               "- Chaque activité est revenue dans son objectif, les données sont vérifiées par rapport à la dernière copie saine et le pilote de crise clôt la crise"),
             t("- A review within 10 working days: what worked, what did not, and the corrective actions (ISMS-09)",
               "- Un retour d'expérience sous 10 jours ouvrés : ce qui a marché, ce qui n'a pas marché et les actions correctives (ISMS-09)")]
    return body


def pra(sysl, acts, fr):
    t = lambda en, f_: f_ if fr else en
    names = {a["id"]: a["name"] for a in acts}
    body = [t("Systems and suppliers in the order they must come back, set by the strictest activity that needs them.",
              "Systèmes et fournisseurs dans l'ordre où ils doivent revenir, fixé par l'activité la plus exigeante qui en dépend."), ""]
    body += _tbl(["#", t("System", "Système"), t("Back within", "Reprise sous"), t("Data loss accepted", "Perte acceptée"), t("Needed by", "Nécessaire pour"),
                  t("Last restore test", "Dernier test de restauration")],
                 [[i + 1, f"{s['id']} {s['name']}", hrs(s["rto"], fr), hrs(s["rpo"], fr), ", ".join(names.get(x, x) for x in dict.fromkeys(s["for"])),
                   t("[TO COMPLETE]", "[À COMPLÉTER]")] for i, s in enumerate(sysl)])
    body += ["", "## " + t("Backups", "Sauvegardes"), "",
             t("- Three copies, on two kinds of storage, one of them offline or immutable so ransomware cannot reach it",
               "- Trois copies, sur deux supports différents, dont une hors ligne ou immuable pour que le rançongiciel ne puisse pas l'atteindre"),
             t("- Backup frequency set by the data loss accepted in the table above", "- Fréquence des sauvegardes fixée par la perte de données acceptée ci-dessus"),
             t("- A restore test at least as often as the tier strategy says, with its date and duration recorded",
               "- Un test de restauration au moins aussi souvent que le prévoit la stratégie du niveau, avec sa date et sa durée"), "",
             "## " + t("Recovery steps for each system", "Étapes de reprise pour chaque système"), "",
             t("1. Confirm the cause is contained (no restore onto an infected environment)", "1. Vérifier que la cause est maîtrisée (pas de restauration sur un environnement infecté)"),
             t("2. Rebuild or fail over to the standby environment", "2. Reconstruire ou basculer sur l'environnement de secours"),
             t("3. Restore data from the last good copy and check it", "3. Restaurer les données depuis la dernière copie saine et les vérifier"),
             t("4. Test with the activity owner before opening to users", "4. Tester avec le responsable de l'activité avant d'ouvrir aux utilisateurs"),
             t("5. Record times in the decision log: compare with the target", "5. Noter les heures dans le journal de décisions : comparer avec l'objectif")]
    return body


def crisis(prof, lead, sysl, fr):
    t = lambda en, f_: f_ if fr else en
    tc = t("[TO COMPLETE]", "[À COMPLÉTER]")
    roles = [(t("Crisis lead", "Pilote de crise"), t("CEO", "Dirigeant"), t("Decides, sets priorities, speaks for the company", "Décide, fixe les priorités, porte la parole de l'entreprise")),
             (t("Deputy crisis lead", "Pilote suppléant"), tc, t("Takes over if the lead is unavailable", "Remplace le pilote s'il est indisponible")),
             (t("IT recovery lead", "Responsable reprise informatique"), t("CTO / IT lead", "CTO / responsable informatique"), t("Runs the IT recovery plan (BCM-04)", "Pilote le plan de reprise informatique (BCM-04)")),
             (t("Security lead", "Responsable sécurité"), lead, t("Contains the attack, keeps the evidence, prepares the authority reports", "Contient l'attaque, préserve les preuves, prépare les déclarations")),
             (t("Communication", "Communication"), tc, t("Staff, customer and partner messages, status page", "Messages au personnel, aux clients et partenaires, page de statut")),
             (t("Legal and data protection", "Juridique et protection des données"), tc, t("Contracts, insurer, GDPR and regulator deadlines", "Contrats, assureur, délais RGPD et régulateurs")),
             (t("Business leads", "Responsables métier"), tc, t("Run the degraded mode of their activity", "Font tourner le mode dégradé de leur activité"))]
    body = ["## " + t("Crisis cell", "Cellule de crise"), ""]
    body += _tbl([t("Role", "Rôle"), t("Who", "Qui"), t("Deputy", "Suppléant"), t("Does", "Rôle concret")], [[r, w, tc, d] for r, w, d in roles])
    ext = [[f"{s['id']} {s['name']}", t("Support line and account manager", "Support et interlocuteur commercial"), tc] for s in sysl if s["key"] in ("hosting", "supplier")]
    ext += [[t("Cyber insurer", "Assureur cyber"), t("Claim line", "Ligne de déclaration de sinistre"), tc],
            ["CERT-FR (ANSSI)", "https://www.cert.ssi.gouv.fr/contact/", "-"]]
    ext += [[r, t("Regulator", "Autorité"), tc] for r in prof.get("regulators", [])]
    body += ["", "## " + t("Outside contacts", "Contacts externes"), ""] + _tbl([t("Who", "Qui"), t("Channel", "Canal"), t("Number or address", "Numéro ou adresse")], ext)
    body += ["", "## " + t("The first hour", "La première heure"), "",
             t("1. Gather the crisis cell (call, then a fixed meeting room or video link known in advance)", "1. Réunir la cellule de crise (appel, puis salle ou visio connue à l'avance)"),
             t("2. Agree on the facts: what is down, since when, which activities, which customers", "2. Établir les faits : qu'est-ce qui est arrêté, depuis quand, quelles activités, quels clients"),
             t("3. Decide whether to activate the continuity plan, and start the decision log", "3. Décider du déclenchement du plan de continuité et ouvrir le journal de décisions"),
             t("4. Start the regulator clocks if it is also a reportable incident", "4. Lancer les délais de déclaration s'il s'agit aussi d'un incident à déclarer"),
             t("5. First message to staff, then to customers, within the hour", "5. Premier message au personnel, puis aux clients, dans l'heure"), "",
             "## " + t("Decision log", "Journal de décisions"), ""]
    body += _tbl([t("Time", "Heure"), t("Fact or decision", "Fait ou décision"), t("By", "Par"), t("Next check", "Prochain point")], [["", "", "", ""]] * 3)
    return body
