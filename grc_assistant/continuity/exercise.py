"""A tabletop exercise built from the client's own risks: the scenario, the injects, and the evaluation sheet."""
from .plans import _tbl, hrs


def build(ws, acts, sysl, fr, scan=None, last=None):
    t = lambda en, f_: f_ if fr else en
    t1 = [a for a in acts if a["tier"] == 1] or acts[:1]
    main = t1[0]
    host = next((s for s in sysl if s["key"] == "hosting"), sysl[0] if sysl else {"id": "", "name": t("the main system", "le système principal")})
    exploited = [v for v in (scan or {}).get("findings", []) if v["exploited"]]
    if exploited:
        v = exploited[0]
        title = t(f"Ransomware through an unpatched flaw ({v['name']})", f"Rançongiciel via une faille non corrigée ({v['name']})")
        why = t(f"Chosen because the last vulnerability scan found {len(exploited)} flaw(s) that attackers use now on your systems.",
                f"Choisi parce que le dernier scan de vulnérabilités a trouvé {len(exploited)} faille(s) exploitée(s) en ce moment sur vos systèmes.")
    else:
        title = t(f"Loss of {host['name']} for a full day", f"Perte de {host['name']} pendant une journée entière")
        why = t("Chosen because most critical activities depend on this hosting.", "Choisi parce que la plupart des activités critiques dépendent de cet hébergement.")
    injects = [
        ("T+0", t(f"{main['name']} stops. Monitoring alerts, customers start calling.", f"{main['name']} s'arrête. Alertes de supervision, les clients commencent à appeler."),
         t("Who is told first? Who calls the crisis cell?", "Qui est prévenu en premier ? Qui réunit la cellule de crise ?"),
         t("Crisis cell gathered within 30 min (BCM-05)", "Cellule de crise réunie sous 30 min (BCM-05)")),
        ("T+30 min", t("IT finds encrypted files on servers and a ransom note." if exploited else f"{host['name']} confirms a major outage with no time to recovery.",
                       "L'informatique trouve des fichiers chiffrés et une demande de rançon." if exploited else f"{host['name']} confirme une panne majeure sans délai de rétablissement."),
         t("Activate the continuity plan? Isolate what?", "Déclencher le plan de continuité ? Isoler quoi ?"),
         t("Plan activated, decision logged with its time", "Plan déclenché, décision notée avec l'heure")),
        ("T+1 h", t("A journalist and a key customer ask what is happening.", "Un journaliste et un client clé demandent ce qui se passe."),
         t("What do we say, who says it?", "Que dit-on, qui le dit ?"),
         t("One approved message, sent by the communication lead", "Un message validé, envoyé par le responsable communication")),
        ("T+1 h 30" if main["rto"] <= 2 else "T+2 h", t("Is this a reportable incident? Personal data may be involved.", "Faut-il déclarer l'incident ? Des données personnelles sont peut-être touchées."),
         t("Which authorities, by when?", "Quelles autorités, dans quels délais ?"),
         t("Clocks started, first notifications drafted (incident mode in the dashboard)", "Délais lancés, premières déclarations préparées (mode incident du tableau de bord)")),
        (f"T+{hrs(main['rto'], fr)}", t(f"The recovery target of {main['name']} is reached.", f"L'objectif de reprise de {main['name']} est atteint."),
         t("Is the activity back, in normal or degraded mode? Is the restored data clean?", "L'activité est-elle revenue, en mode normal ou dégradé ? Les données restaurées sont-elles saines ?"),
         t(f"Back within {hrs(main['rto'], fr)}, or the degraded mode running", f"Reprise sous {hrs(main['rto'], fr)}, ou mode dégradé en place")),
    ]
    body = [f"**{t('Scenario', 'Scénario')}{' :' if fr else ':'} {title}**", "", why, "",
            t("Format: a two-hour tabletop exercise around a table. Nothing is switched off. A facilitator reads each inject; the team says what it does and the plan is checked against it.",
              "Format : exercice sur table de deux heures. Rien n'est coupé. Un animateur lit chaque événement ; l'équipe dit ce qu'elle fait et on confronte au plan."), "",
            t(f"Last exercise recorded: {last}." if last else "No exercise recorded yet: ISO 27001 (A.5.30) and DORA expect the plans to be tested.",
              f"Dernier exercice enregistré : {last}." if last else "Aucun exercice enregistré : l'ISO 27001 (A.5.30) et DORA attendent que les plans soient testés."), "",
            "## " + t("Injects", "Déroulé"), ""]
    body += _tbl([t("Time", "Temps"), t("What happens", "Ce qui se passe"), t("Question to the team", "Question à l'équipe"), t("Expected from the plan", "Attendu selon le plan")],
                 [list(x) for x in injects])
    body += ["", "## " + t("Evaluation sheet", "Grille d'évaluation"), ""]
    body += _tbl([t("Check", "Point"), t("Target", "Cible"), t("Observed", "Constaté"), "OK"],
                 [[t("Crisis cell gathered", "Cellule de crise réunie"), "30 min", "", ""],
                  [t("Plan activation decided and logged", "Déclenchement décidé et noté"), "1 h", "", ""],
                  [t("First message to staff and customers", "Premier message au personnel et aux clients"), "1 h", "", ""],
                  [t("Authority deadlines identified", "Délais de déclaration identifiés"), "2 h", "", ""],
                  *[[t(f"{a['name']} back or in degraded mode", f"{a['name']} revenue ou en mode dégradé"), hrs(a["rto"], fr), "", ""] for a in t1],
                  [t("Contacts in BCM-05 reachable", "Contacts de BCM-05 joignables"), "100 %", "", ""]])
    body += ["", "## " + t("After the exercise", "Après l'exercice"), "",
             t("- Each gap becomes a corrective action (ISMS-09) with an owner and a date", "- Chaque écart devient une action corrective (ISMS-09) avec un responsable et une date"),
             t("- Record the exercise in isms_records.csv (type exercise): the audit readiness check looks for it",
               "- Enregistrer l'exercice dans isms_records.csv (type exercise) : le contrôle de préparation à l'audit le recherche")]
    return title, body
