"""Client dashboard: one offline HTML page built from the evidence register (English or French).

No external files, fonts or scripts: the page can be emailed to a client or printed to PDF.
Colours follow a validated palette: each status has its own colour (grey, amber, light blue, blue, green), AI Act
categories use the reserved status colours, always with an icon and a label.
"""
import html
import json

from . import gap, register
from . import safecells

STR = {
    "en": {
        "title": "Security and compliance dashboard", "prepared": "Prepared by Ahmed Mejbri",
        "report_date": "Report date", "fictional": "Fictional client (demo data)",
        "since": "since", "gl_more": "Regulations and work in progress", "gl_more_sub": "Each line is scored through the ISO 27001 controls it maps to, or counts what has been received so far.", "glance": "At a glance", "glance_sub": "The main figures as charts. Hover any shape for the exact numbers.",
        "status_mix": "Where the ISO 27001 requirements stand", "reqs": "requirements",
        "plan_title": "Action plan over time", "plan_sub": "Total actions due by each date. Each step is a deadline.",
        "plan_tip": "{d}: {k} due (total {t}, {p} P1)", "actions_word": "actions",
        "risk_title": "Supplier risk before and after treatment", "risk_sub": "High and critical risks across all suppliers.",
        "risk_before": "High before", "risk_cut": "Reduced", "risk_after": "High after",
        "ai_mix": "AI systems by AI Act category", "q_ready": "Answers ready", "q_ready_sub": "{r} of {n} questions",
        "prof_title": "Client profile", "prof_sub": "From the scoping questionnaire. What applies to this client, why, and who checks it.",
        "prof_keys": {"country": "Country", "sector": "Activity", "employees": "Employees", "ai": "AI", "goal": "Goal", "target_date": "Target date", "languages": "Languages"},
        "types": {"law": "Imposed by law", "contract": "Required by customers", "chosen": "Chosen"},
        "to_confirm": "to confirm", "na_title": "Checked, does not apply", "regs": "Regulators and bodies to know", "trigger": "Trigger",
        "steps_title": "Engagement steps", "steps_sub": "The work in order. Each step gives the client something concrete.",
        "st": {"done": "Done", "next": "Next", "open": "Still open, do it now", "todo": "To do", "skip": "Does not apply"}, "run": "Run",
        "prog_title": "Progress over time", "prog_sub": "ISO 27001 readiness at each report. Hover a point for details.",
        "prog_tip": "{d}: {p}% ready · {k} P1 actions",
        "docs_ring": "Documents received", "docs_req_sub": "{r} of {n} requested",
        "dl_title": "Deadlines", "cal_title": "Regulatory calendar", "cal_sub": "Dates that apply to this client. Grey = already in force.",
        "today": "today", "clk_title": "If an incident happens", "clk_sub": "Who must be told, and how fast, counted from detection.",
        "clk_free": "no fixed delay",
        "inc_when": "Detected on", "inc_personal": "Personal data involved", "inc_major": "Major incident (service down, many clients)",
        "inc_exploited": "Exploited flaw in our product", "inc_prep": "Prepare report", "inc_copy": "Copy", "inc_copied": "Copied",
        "inc_open": "Official page", "inc_mail": "Email draft", "inc_close": "Close", "inc_due": "Due", "inc_left": "left", "inc_late": "late",
        "inc_note": "Draft to complete. Check it, then send it yourself through the official channel. Nothing is sent from here.",
        "inc_none": "Nothing to report for these answers.",
        "sum_title": "Summary",
        "au_title": "Certification audit readiness", "au_sub": "ISO 27001 audit planned for {d}. Stage 1 reads the documents, Stage 2 checks the ISMS really runs. Self-check, not the auditor's checklist.",
        "au_s": ["Stage 1 · documents", "Stage 2 · in operation"], "au_ready": "Ready", "au_not": "Not yet", "au_cnt": "{o}/{n} checks pass", "au_n": "{b} blocker(s) · {w} watch point(s)", "au_blk": "blocker", "au_watch": "watch point",
        "sum_audit": "Certification audit: Stage 1 <b>{a}</b>, Stage 2 <b>{b}</b>.",
        "ex_title": "Exceptions", "ex_sub": "Rules not met yet, accepted by management with a compensating measure and an end date.",
        "ex_state": {"expired": "expired", "soon": "ends soon", "active": "active"}, "ex_until": "until",
        "sum_exc": "<b>{k}</b> exception(s) have expired: management must renew or close them.",
        "fr_title": "Proof to refresh", "fr_sub": "Proof older than 12 months no longer shows the control works. Ask the owner for a recent one.",
        "fr_exp": "expired", "fr_soon": "expires soon", "fr_on": "dated", "fr_undated": "{n} proofs have no date.",
        "sum_fresh": "<b>{k}</b> proofs are older than 12 months: until they are renewed, readiness is really <b>{p}%</b>.",
        "sum_iso": "{c} meets <b>{p}%</b> of ISO 27001 today: {e} of {n} requirements are proven with evidence.",
        "sum_p1": "<b>{k} actions</b> block certification and are due by {d}.", "sum_p1_none": "No action blocks certification.",
        "sum_weak": "The weakest area is <b>{t}</b> ({p}%), the strongest is {s} ({q}%).",
        "sum_late": "<b>{k} actions are overdue.</b>", "sum_late_none": "No action is overdue.",
        "sum_sup": "Supplier risk: {b} high risks before treatment, <b>{a}</b> left after.",
        "sum_ai": "<b>{k} AI systems</b> need action under the AI Act.",
        "late": "Overdue actions", "late_sub": "as of {d}", "late_days": "{d} days late",
        "owners_title": "Actions per owner", "owners_sub": "Who carries the plan. Red = P1, needed for certification.",
        "owners_other": "P2 to P4",
        "heat_title": "Supplier risk heat map", "heat_sub": "Each cell counts risks by likelihood and impact. Hover a cell to see them.",
        "heat_before": "Before treatment", "heat_after": "After treatment",
        "lik": "Likelihood", "imp": "Impact",
        "lik_l": ["Unlikely", "Possible", "Likely", "Almost certain"], "imp_l": ["Minor", "Significant", "Serious", "Critical"],
        "lvl": {"Low": "Low", "Medium": "Medium", "High": "High", "Critical": "Critical"},
        "nav": {"profile": "Client profile", "steps": "Steps", "deadlines": "Deadlines", "glance": "At a glance", "overview": "Overview", "iso": "ISO 27001", "frameworks": "Regulations", "ai": "AI Act",
                "suppliers": "Suppliers", "ebios": "EBIOS RM", "vulns": "Vulnerabilities", "questionnaires": "Questionnaires", "actions": "Actions", "register": "Evidence register"},
        "readiness": "ISO 27001 readiness", "of_req": "{n} applicable requirements",
        "p1": "Certification blockers", "p1_sub": "P1 actions, due within 30 days",
        "docs": "Required documents", "docs_sub": "written or better, out of {n}",
        "aims": "ISO 42001 readiness", "ai_high": "AI systems needing action", "ai_high_sub": "{p} prohibited, {h} high-risk",
        "sup_t1": "Tier 1 suppliers", "sup_t1_sub": "{r} with high residual risk",
        "next": "Due in the next 30 days", "none_due": "Nothing due in the next 30 days.",
        "iso_title": "ISO 27001 status by theme", "iso_sub": "Share of applicable requirements at each stage. Not applicable lines are excluded.",
        "fw_capped": "{k} need work beyond ISO 27001", "fw_title": "Regulation coverage through ISO 27001", "fw_sub": "Each requirement is scored from the ISO 27001 controls it maps to. One piece of evidence counts everywhere it applies. Where ISO 27001 only partly covers a requirement, it counts for at most 50% until the extra work is proven.",
        "fw_counts": "{m} met · {p} partial · {g} not started", "met_note": "Met = mapped controls implemented or evidenced on average.",
        "ai_title": "AI systems and AI Act category", "ai_sub": "First screening to confirm with legal counsel.",
        "sup_title": "Suppliers", "q_title": "Questionnaires",
        "eb_title": "EBIOS RM risk analysis", "eb_sub": "Draft of {d}, to confirm in workshops with the client. Severity 1 to 4, likelihood 1 to 4.",
        "eb_t": ["Risk sources retained", "Stakeholders in the danger zone", "Unacceptable risks", "Measures to do"],
        "eb_h": ["out of {n} studied", "easiest paths for an attacker", "{n} once the plan is done", "out of {n} in the plan"],
        "eb_cols": ["ID", "Scenario", "Before", "After", "Owner"],
        "v_title": "Vulnerabilities", "v_sub": "From the client's own vulnerability scans, checked against the list of flaws attackers are using right now. Fix the top of the list first.",
        "v_expl": "Used by attackers now", "v_expl_h": "found on your systems", "v_week": "To fix within 7 days", "v_week_h": "deadline set by the policy",
        "v_fixed": "Fixed since last scan", "v_fixed_h": "scan of {d}", "v_open": "Still open", "v_open_h": "{h} hosts scanned",
        "v_cols": ["Fix within", "Vulnerability", "Hosts", "Why", "Since last scan"], "v_days": "days",
        "v_why": {"x": "attackers use it now", "r": "used by ransomware", "critical": "critical", "high": "high", "medium": "medium"},
        "v_tr": {"new": "new", "open": "still open", "": ""}, "v_trend": "Open vulnerabilities per scan",
        "v_w_title": "Threat watch", "v_w_sub": "Public official alerts (CISA, CERT-FR) about products this client uses, last {n} days. Nothing was run on the client's systems.",
        "v_w_x": "exploited", "v_w_net": "internet-facing", "v_w_more": "{k} more in the watch report",
        "sum_vuln": "<b>{k}</b> flaw(s) that attackers use now were found on your systems: fix within {d} days.",
        "act_title": "Action plan", "act_sub": "Dates count from the report date. P1 = needed for certification.",
        "reg_title": "Evidence register", "reg_sub": "Every requirement in one place. Exported as register.csv in the client folder.",
        "show_table": "Show as table", "search": "Search", "all": "All", "framework": "Framework", "status": "Status",
        "owner": "Owner", "to_assign": "to assign", "due": "Due", "in_days": "in {d} days", "results": "{n} shown",
        "cols_act": ["Priority", "Ref", "Requirement", "Now", "Action", "Owner", "Due"],
        "cols_reg": ["Framework", "Ref", "Requirement", "Status", "Evidence seen", "Owner"],
        "cols_ai": ["ID", "System", "Role", "Category", "Why", "Deadline"],
        "cols_sup": ["Supplier", "Service", "Tier", "Risks", "High before", "High after treatment", "Owner"],
        "cols_q": ["File", "Questions", "Ready", "To check"],
        "cols_theme": ["Theme", "Applicable", "Maturity"],
        "theme_btn": "Theme", "print": "Print or save as PDF",
        "foot": "Readiness assessment, not a certification audit. Control names are short descriptions, not the official ISO titles. Built with grc-consultant-assistant.",
        "cat": {"prohibited": "Prohibited", "high": "High-risk", "limited": "Transparency duties", "minimal": "Minimal risk"},
        "role": {"provider": "provider", "deployer": "deployer", "both": "provider and deployer"},
    },
    "fr": {
        "title": "Tableau de bord sécurité et conformité", "prepared": "Préparé par Ahmed Mejbri",
        "report_date": "Date du rapport", "fictional": "Client fictif (données de démonstration)",
        "since": "depuis le", "gl_more": "Réglementations et travaux en cours", "gl_more_sub": "Chaque ligne est notée via les mesures ISO 27001 associées, ou compte ce qui a déjà été reçu.", "glance": "En un coup d'œil", "glance_sub": "Les chiffres clés en graphiques. Survolez une forme pour voir le détail.",
        "status_mix": "Où en sont les exigences ISO 27001", "reqs": "exigences",
        "plan_title": "Plan d'action dans le temps", "plan_sub": "Nombre total d'actions à échéance à chaque date. Chaque marche est une échéance.",
        "plan_tip": "{d} : {k} à échéance (total {t}, dont {p} P1)", "actions_word": "actions",
        "risk_title": "Risque fournisseurs avant et après traitement", "risk_sub": "Risques élevés et critiques, tous fournisseurs confondus.",
        "risk_before": "Élevés avant", "risk_cut": "Réduits", "risk_after": "Élevés après",
        "ai_mix": "Systèmes d'IA par catégorie AI Act", "q_ready": "Réponses prêtes", "q_ready_sub": "{r} sur {n} questions",
        "prof_title": "Profil du client", "prof_sub": "Issu du questionnaire de cadrage. Ce qui s'applique au client, pourquoi, et qui le contrôle.",
        "prof_keys": {"country": "Pays", "sector": "Activité", "employees": "Salariés", "ai": "IA", "goal": "Objectif", "target_date": "Date cible", "languages": "Langues"},
        "types": {"law": "Imposé par la loi", "contract": "Exigé par les clients", "chosen": "Choisi"},
        "to_confirm": "à confirmer", "na_title": "Vérifié, ne s'applique pas", "regs": "Autorités et organismes à connaître", "trigger": "Déclencheur",
        "steps_title": "Étapes de la mission", "steps_sub": "Le travail dans l'ordre. Chaque étape apporte au client un livrable concret.",
        "st": {"done": "Fait", "next": "Suivant", "open": "Restée ouverte, à faire maintenant", "todo": "À faire", "skip": "Ne s'applique pas"}, "run": "Commande",
        "prog_title": "Progrès dans le temps", "prog_sub": "Préparation ISO 27001 à chaque rapport. Survolez un point pour le détail.",
        "prog_tip": "{d} : {p} % · {k} actions P1",
        "docs_ring": "Documents reçus", "docs_req_sub": "{r} sur {n} demandés",
        "dl_title": "Échéances", "cal_title": "Calendrier réglementaire", "cal_sub": "Les dates qui concernent ce client. Gris = déjà en vigueur.",
        "today": "aujourd'hui", "clk_title": "En cas d'incident", "clk_sub": "Qui prévenir, et en combien de temps, à partir de la détection.",
        "clk_free": "sans délai fixe",
        "inc_when": "Détecté le", "inc_personal": "Données personnelles touchées", "inc_major": "Incident majeur (service arrêté, nombreux clients)",
        "inc_exploited": "Faille exploitée dans notre produit", "inc_prep": "Préparer le rapport", "inc_copy": "Copier", "inc_copied": "Copié",
        "inc_open": "Page officielle", "inc_mail": "Brouillon d'e-mail", "inc_close": "Fermer", "inc_due": "Échéance", "inc_left": "restant", "inc_late": "de retard",
        "inc_note": "Brouillon à compléter. Vérifiez-le, puis envoyez-le vous-même par le canal officiel. Rien n'est envoyé d'ici.",
        "inc_none": "Rien à déclarer avec ces réponses.",
        "sum_title": "Synthèse",
        "au_title": "Préparation à l'audit de certification", "au_sub": "Audit ISO 27001 prévu le {d}. L'étape 1 examine les documents, l'étape 2 vérifie que le SMSI fonctionne vraiment. Autocontrôle, pas la grille de l'auditeur.",
        "au_s": ["Étape 1 · documents", "Étape 2 · fonctionnement"], "au_ready": "Prêt", "au_not": "Pas encore", "au_cnt": "{o}/{n} points validés", "au_n": "{b} bloquant(s) · {w} point(s) d'attention", "au_blk": "bloquant", "au_watch": "point d'attention",
        "sum_audit": "Audit de certification : étape 1 <b>{a}</b>, étape 2 <b>{b}</b>.",
        "ex_title": "Dérogations", "ex_sub": "Règles pas encore respectées, acceptées par la direction avec une mesure compensatoire et une date de fin.",
        "ex_state": {"expired": "expirée", "soon": "fin proche", "active": "active"}, "ex_until": "jusqu'au",
        "sum_exc": "<b>{k}</b> dérogation(s) ont expiré : la direction doit les renouveler ou les clore.",
        "fr_title": "Preuves à renouveler", "fr_sub": "Une preuve de plus de 12 mois ne montre plus que la mesure fonctionne. Demander une preuve récente au responsable.",
        "fr_exp": "expirée", "fr_soon": "expire bientôt", "fr_on": "datée du", "fr_undated": "{n} preuves n'ont pas de date.",
        "sum_fresh": "<b>{k}</b> preuves ont plus de 12 mois : tant qu'elles ne sont pas renouvelées, la préparation réelle est de <b>{p} %</b>.",
        "sum_iso": "{c} répond aujourd'hui à <b>{p} %</b> de l'ISO 27001 : {e} exigences sur {n} sont prouvées.",
        "sum_p1": "<b>{k} actions</b> bloquent la certification et sont à traiter avant le {d}.", "sum_p1_none": "Aucune action ne bloque la certification.",
        "sum_weak": "Le domaine le plus faible est <b>{t}</b> ({p} %), le plus solide est {s} ({q} %).",
        "sum_late": "<b>{k} actions sont en retard.</b>", "sum_late_none": "Aucune action n'est en retard.",
        "sum_sup": "Risque fournisseurs : {b} risques élevés avant traitement, <b>{a}</b> après.",
        "sum_ai": "<b>{k} systèmes d'IA</b> sont à traiter au titre de l'AI Act.",
        "late": "Actions en retard", "late_sub": "au {d}", "late_days": "{d} jours de retard",
        "owners_title": "Actions par responsable", "owners_sub": "Qui porte le plan. Rouge = P1, nécessaire à la certification.",
        "owners_other": "P2 à P4",
        "heat_title": "Cartographie des risques fournisseurs", "heat_sub": "Chaque case compte les risques selon leur vraisemblance et leur impact. Survolez une case pour les voir.",
        "heat_before": "Avant traitement", "heat_after": "Après traitement",
        "lik": "Vraisemblance", "imp": "Impact",
        "lik_l": ["Peu probable", "Possible", "Probable", "Quasi certain"], "imp_l": ["Mineur", "Significatif", "Grave", "Critique"],
        "lvl": {"Low": "Faible", "Medium": "Moyen", "High": "Élevé", "Critical": "Critique"},
        "nav": {"profile": "Profil client", "steps": "Étapes", "deadlines": "Échéances", "glance": "En un coup d'œil", "overview": "Vue d'ensemble", "iso": "ISO 27001", "frameworks": "Réglementations", "ai": "AI Act",
                "suppliers": "Fournisseurs", "ebios": "EBIOS RM", "vulns": "Vulnérabilités", "questionnaires": "Questionnaires", "actions": "Actions", "register": "Registre des preuves"},
        "readiness": "Préparation ISO 27001", "of_req": "{n} exigences applicables",
        "p1": "Points bloquants", "p1_sub": "actions P1, à traiter sous 30 jours",
        "docs": "Documents exigés", "docs_sub": "au moins rédigés, sur {n}",
        "aims": "Préparation ISO 42001", "ai_high": "Systèmes d'IA à traiter", "ai_high_sub": "{p} interdit(s), {h} à haut risque",
        "sup_t1": "Fournisseurs de niveau 1", "sup_t1_sub": "{r} avec un risque résiduel élevé",
        "next": "À traiter dans les 30 prochains jours", "none_due": "Rien à traiter dans les 30 prochains jours.",
        "iso_title": "Statut ISO 27001 par thème", "iso_sub": "Part des exigences applicables à chaque étape. Les lignes non applicables sont exclues.",
        "fw_capped": "{k} demandent un travail hors ISO 27001", "fw_title": "Couverture réglementaire via l'ISO 27001", "fw_sub": "Chaque exigence est notée à partir des mesures ISO 27001 associées. Une preuve compte partout où elle s'applique. Quand l'ISO 27001 ne couvre qu'une partie d'une exigence, elle compte pour 50 % au plus tant que le travail complémentaire n'est pas prouvé.",
        "fw_counts": "{m} atteintes · {p} partielles · {g} non commencées", "met_note": "Atteinte = mesures associées mises en œuvre ou prouvées en moyenne.",
        "ai_title": "Systèmes d'IA et catégorie AI Act", "ai_sub": "Premier filtrage à confirmer avec un conseil juridique.",
        "sup_title": "Fournisseurs", "q_title": "Questionnaires",
        "eb_title": "Analyse de risque EBIOS RM", "eb_sub": "Projet du {d}, à confirmer en atelier avec le client. Gravité de 1 à 4, vraisemblance de 1 à 4.",
        "eb_t": ["Sources de risque retenues", "Parties prenantes en zone de danger", "Risques inacceptables", "Mesures à faire"],
        "eb_h": ["sur {n} étudiées", "chemins les plus faciles pour un attaquant", "{n} une fois le plan réalisé", "sur {n} dans le plan"],
        "eb_cols": ["ID", "Scénario", "Avant", "Après", "Responsable"],
        "v_title": "Vulnérabilités", "v_sub": "D'après les scans de vulnérabilités du client, rapprochés de la liste des failles exploitées en ce moment par des attaquants. Corriger le haut de la liste d'abord.",
        "v_expl": "Exploitées en ce moment", "v_expl_h": "trouvées sur vos systèmes", "v_week": "À corriger sous 7 jours", "v_week_h": "délai fixé par la politique",
        "v_fixed": "Corrigées depuis le dernier scan", "v_fixed_h": "scan du {d}", "v_open": "Toujours ouvertes", "v_open_h": "{h} hôtes scannés",
        "v_cols": ["Corriger sous", "Vulnérabilité", "Hôtes", "Pourquoi", "Depuis le dernier scan"], "v_days": "jours",
        "v_why": {"x": "exploitée en ce moment", "r": "utilisée par des rançongiciels", "critical": "critique", "high": "élevée", "medium": "moyenne"},
        "v_tr": {"new": "nouvelle", "open": "toujours ouverte", "": ""}, "v_trend": "Vulnérabilités ouvertes par scan",
        "v_w_title": "Veille menaces", "v_w_sub": "Alertes officielles publiques (CISA, CERT-FR) sur les produits utilisés par le client, {n} derniers jours. Rien n'a été lancé sur les systèmes du client.",
        "v_w_x": "exploitée", "v_w_net": "exposé sur internet", "v_w_more": "{k} de plus dans le rapport de veille",
        "sum_vuln": "<b>{k}</b> faille(s) exploitée(s) en ce moment trouvée(s) sur vos systèmes : à corriger sous {d} jours.",
        "act_title": "Plan d'action", "act_sub": "Échéances calculées depuis la date du rapport. P1 = nécessaire à la certification.",
        "reg_title": "Registre des preuves", "reg_sub": "Toutes les exigences au même endroit. Exporté dans register.csv, dans le dossier du client.",
        "show_table": "Afficher en tableau", "search": "Rechercher", "all": "Tous", "framework": "Référentiel", "status": "Statut",
        "owner": "Responsable", "to_assign": "à désigner", "due": "Échéance", "in_days": "dans {d} jours", "results": "{n} affichées",
        "cols_act": ["Priorité", "Réf.", "Exigence", "Aujourd'hui", "Action", "Responsable", "Échéance"],
        "cols_reg": ["Référentiel", "Réf.", "Exigence", "Statut", "Preuve vue", "Responsable"],
        "cols_ai": ["ID", "Système", "Rôle", "Catégorie", "Pourquoi", "Échéance"],
        "cols_sup": ["Fournisseur", "Service", "Niveau", "Risques", "Élevés avant", "Élevés après traitement", "Responsable"],
        "cols_q": ["Fichier", "Questions", "Prêtes", "À vérifier"],
        "cols_theme": ["Thème", "Applicables", "Maturité"],
        "theme_btn": "Thème", "print": "Imprimer ou enregistrer en PDF",
        "foot": "Évaluation de préparation, pas un audit de certification. Les intitulés des mesures sont des descriptions courtes, pas les titres officiels de la norme. Réalisé avec grc-consultant-assistant.",
        "cat": {"prohibited": "Interdit", "high": "Haut risque", "limited": "Obligations de transparence", "minimal": "Risque minimal"},
        "role": {"provider": "fournisseur", "deployer": "déployeur", "both": "fournisseur et déployeur"},
    },
}

STAGES = ["not started", "in progress", "documented", "implemented", "evidenced"]


def _themes(lines, lang):
    out = {}
    for r in lines:
        name = r["theme_fr"] if lang == "fr" else r["theme"]
        t = out.setdefault(name, {"name": name, "counts": {s: 0 for s in STAGES}, "na": 0, "scores": []})
        if r["status"] == "n/a":
            t["na"] += 1
        else:
            t["counts"][r["status"]] += 1
            t["scores"].append(r["score"])
    for t in out.values():
        t["applicable"] = len(t["scores"])
        t["pct"] = round(sum(t["scores"]) / len(t["scores"]), 1) if t["scores"] else 0
        del t["scores"]
    return list(out.values())


def _pct(lines):
    s = [r["score"] for r in lines if r["status"] != "n/a"]
    return (round(sum(s) / len(s), 1) if s else 0), len(s)


def _history(ws, day, view):
    """One line per report date in history.csv, so progress can be shown over time."""
    import csv
    path = ws.dir / "history.csv"
    cols = ["date", "iso27001", "iso42001", "p1", "actions"]
    rows = list(csv.DictReader(open(path, encoding="utf-8"))) if path.exists() else []
    k = view["kpi"]
    rows = [r for r in rows if r["date"] != day] + [{"date": day, "iso27001": k.get("iso", {}).get("pct", ""),
                                                      "iso42001": k.get("aims", {}).get("pct", ""), "p1": k["p1"],
                                                      "actions": len(view["actions"])}]
    rows.sort(key=lambda r: r["date"])
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = safecells.DictWriter(f, cols)
        w.writeheader()
        w.writerows({c: r.get(c, "") for c in cols} for r in rows)
    num = lambda v: float(v) if v not in ("", None) else None
    return [{"date": r["date"], "iso": num(r["iso27001"]), "aims": num(r["iso42001"]), "p1": num(r["p1"])} for r in rows]


def _freshness(iso, asof):
    """Proof older than 12 months no longer proves the control works. Undated proof is flagged too."""
    from datetime import date, timedelta
    try:
        ref = date.fromisoformat(asof)
    except (TypeError, ValueError):
        ref = date.today()
    out = {"expired": [], "soon": [], "undated": 0, "pct_if": None}
    ev = [r for r in iso if r["status"] == "evidenced" and r["source"] == "evidence.csv"]
    for r in ev:
        d = r["notes"].replace("last reviewed", "").strip()
        try:
            exp = date.fromisoformat(d) + timedelta(days=365)
        except ValueError:
            out["undated"] += 1
            continue
        item = {"id": r["id"], "req": r["requirement"], "req_fr": r.get("requirement_fr") or r["requirement"],
                "date": d, "exp": exp.isoformat(), "owner": r["owner"]}
        if exp < ref:
            out["expired"].append(item)
        elif exp <= ref + timedelta(days=60):
            out["soon"].append(item)
    if out["expired"]:
        gone = {x["id"] for x in out["expired"]}
        out["pct_if"] = _pct([{**r, "status": "implemented", "score": gap.SCORE.get("implemented")} if r["id"] in gone else r for r in iso])[0]
    return out


def _vulns(ws, asof):
    """Latest imported scan (with the trend across all imports) and the latest threat watch, for the Vulnerabilities section."""
    from datetime import date as _d
    from . import vulnscan, watch
    ref = _d.fromisoformat(asof) if isinstance(asof, str) else asof
    sc, w = vulnscan.latest(ws, ref), watch.latest(ws, ref)
    if not sc and not w:
        return None
    hist = []
    for f in sorted((ws.dir / "checks").glob("scan_*.json")):
        x = json.loads(f.read_text(encoding="utf-8"))
        hist.append({"date": x["date"], "open": len(x["findings"]), "exploited": sum(v["exploited"] for v in x["findings"])})
    out = {"hist": hist, "watch": None, "scan": None}
    if sc:
        out["scan"] = {"date": sc["date"], "hosts": sc["hosts"], "fixed": sc.get("fixed", []), "previous": sc.get("previous"),
                       "items": [{k: v[k] for k in ("name", "cves", "hosts", "level", "cvss", "exploited", "ransomware", "fix_within_days")}
                                 | {"trend": v.get("trend", "")} for v in sc["findings"]]}
    if w:
        out["watch"] = {"date": w["date"], "days": w["days"], "products": len(w["stack"]),
                        "items": [{k: f[k] for k in ("id", "title", "stack", "exploited", "exposed", "fix_within_days", "link", "source")} for f in w["found"][:8]],
                        "total": len(w["found"])}
    return out


def _ebios(ws, lang):
    """Summary of the latest EBIOS RM analysis, in the dashboard's language when it was run in both."""
    sfx = gap._sfx(lang)
    for p in (ws.dir / "checks" / f"ebios_summary{x}.json" for x in (sfx, "" if sfx else "_fr")):
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    return None


def build(ws, start=None, lang=None):
    lang = gap._lang(ws, lang)
    data = register.build(ws, start, lang)
    s = STR[lang]
    st = gap.TEXT[lang]["status"]
    iso = data["iso27001"] or []
    aims = data["iso42001"] or []
    view = {"lang": lang, "s": s, "status_label": st, "stages": STAGES, "date": data["date"],
            "client": data["client"], "fictional": data["fictional"], "kpi": {}, "themes": [], "aims_themes": [],
            "coverage": [], "ai": data["ai"], "suppliers": data["suppliers"], "questionnaires": data["questionnaires"],
            "actions": data["actions"], "register": []}
    if iso:
        p, n = _pct(iso)
        docs = [r for r in iso if r["type"] == "clause" and r["document"]]
        view["kpi"]["iso"] = {"pct": p, "n": n, "source": iso[0]["source"]}
        if docs:
            view["kpi"]["docs"] = {"ok": sum((r["score"] or 0) >= 50 for r in docs), "n": len(docs)}
        view["themes"] = _themes(iso, lang)
        for fw, c in data["coverage"].items():
            view["coverage"].append({"name": fw, "pct": c["pct"], "met": c["met"], "partial": c["partial"],
                                     "gap": c["gap"], "n": len(c["items"]), "capped": c.get("capped", 0)})
    if aims:
        p, n = _pct(aims)
        view["kpi"]["aims"] = {"pct": p, "n": n}
        view["aims_themes"] = _themes(aims, lang)
        view["coverage"].append({"name": "ISO 42001", "pct": p, "met": sum((r["score"] or 0) >= 75 for r in aims if r["status"] != "n/a"),
                                 "partial": sum(0 < (r["score"] or 0) < 75 for r in aims if r["status"] != "n/a"),
                                 "gap": sum(r["status"] == "not started" for r in aims), "n": n})
    view["kpi"]["p1"] = sum(a["priority"] == "P1" for a in data["actions"])
    view["fresh"] = _freshness(iso, data["date"])
    view["exc"] = [e for e in data.get("exceptions", []) if e["state"] != "closed"]
    view["vuln"] = _vulns(ws, data["date"])
    view["ebios"] = _ebios(ws, lang)
    if (ws.output / "isms").exists() and iso:
        from . import audit_ready
        a = audit_ready.check(ws, None, lang)
        view["audit"] = {"date": a["audit_date"], "s1": a["stage1"], "s2": a["stage2"],
                         "todo": [{"stage": c["stage"], "ref": c["ref"], "what": c["what"], "fix": c["fix"], "level": c["level"]} for c in a["checks"] if not c["ok"]]}
    if data["ai"]:
        view["kpi"]["ai"] = {"p": sum(a["category"] == "prohibited" for a in data["ai"]),
                             "h": sum(a["category"] == "high" for a in data["ai"])}
    if data["suppliers"]:
        t1 = [x for x in data["suppliers"] if x["tier"] == 1]
        view["kpi"]["sup"] = {"t1": len(t1), "res": sum(x["residual_high"] > 0 for x in t1)}
    for r in iso + aims:
        view["register"].append({"fw": r["framework"], "id": r["id"],
                                 "req": r["requirement_fr"] if lang == "fr" and r["requirement_fr"] else r["requirement"],
                                 "status": r["status"], "evidence": r["evidence"], "owner": r["owner"]})

    prof = ws.dir / "profile.json"
    if prof.exists():
        p = json.loads(prof.read_text(encoding="utf-8"))
        rings = {x["ring"] for x in p["applies"] if x["ring"]}
        view["coverage"] = [c for c in view["coverage"] if c["name"] == "ISO 42001" or c["name"] in rings]
        from .intake import tr
        view["profile"] = {"labels": p["labels"][lang], "answers": p["answers"], "regulators": [tr(r, lang) for r in p["regulators"]],
                           "applies": [{**x, "name": tr(x["name"], lang), "why": x["why"][lang], "regulator": tr(x["regulator"], lang), "when": tr(x["when"], lang)}
                                       for x in p["applies"]],
                           "clocks": [], "calendar": [],
                           "na": [{"name": tr(x["name"], lang), "why": x["why"][lang]} for x in p["not_applicable"]]}
        from . import calendar_, incident
        view["profile"]["clocks"] = [{k: c[k] for k in ("fw", "who", "what", "secs", "note", "cond", "fields", "link")} for c in incident.clocks(p, lang)]
        view["profile"]["calendar"] = calendar_.events(ws, lang)
        for name in (f"evidence_request{gap._sfx(lang)}.json", "evidence_request.json", "evidence_request_fr.json"):
            if (ws.dir / name).exists():
                ev = json.loads((ws.dir / name).read_text(encoding="utf-8"))
                view["docs"] = {"total": ev["total"], "received": ev["received"]}
                break
    view["history"] = _history(ws, data["date"], view)
    from . import workflow
    view["steps"] = [{**x, "title": x["title"][lang], "gives": x["gives"][lang]} for x in workflow.status(ws)]
    for x in view["steps"]:
        if x["id"] == "dashboard" and x["state"] != "done":
            x["state"] = "done"
    if not any(x.get("next") for x in view["steps"]):
        nxt = next((x for x in view["steps"] if x["state"] == "todo"), None)
        if nxt:
            nxt["state"], nxt["next"] = "next", True

    # "<" only occurs inside JSON strings; escaped, no client text can open or close a tag or comment in the page
    payload = json.dumps(view, ensure_ascii=False).replace("<", "\\u003c")
    title = f"{html.escape(data['client'])} · {s['title']}"
    page = TEMPLATE.replace("__LANG__", lang).replace("__TITLE__", title).replace("__DATA__", payload)
    out = ws.output / f"dashboard{gap._sfx(lang)}.html"
    out.write_text(page, encoding="utf-8")
    return (f"{ws.label}: dashboard written to output/{out.name} ({len(view['register'])} register lines, "
            f"{len(data['actions'])} actions); register.csv updated.")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="__LANG__">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
:root{color-scheme:light;--page:#f7f7f5;--surface:#ffffff;--ink:#1b1b1a;--ink-2:#63625e;--hair:#e6e5e0;--axis:#bdbcb7;
--ring:rgba(27,27,26,.10);--accent:#1b64be;--hover:rgba(27,27,26,.04);--mono:ui-monospace,"Cascadia Mono",Consolas,monospace;
--s0:#b5b5b5;--s1:#e9a826;--s2:#84b9f3;--s3:#1b64be;--s4:#0b7a22;--bar:#2370cd;
--good:#0aac23;--warn:#fbb315;--serious:#f18a59;--crit:#dc3c3d;--good-ink:#006c10}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])){color-scheme:dark;--page:#0f0f0e;--surface:#1a1a19;
--ink:#eeeeec;--ink-2:#9e9d98;--hair:#2f2f2d;--axis:#4a4946;--ring:rgba(255,255,255,.10);--accent:#6aabf1;--hover:rgba(255,255,255,.05);
--s0:#5a5a5a;--s1:#e9a826;--s2:#7fb6f2;--s3:#2a6fc9;--s4:#1f9a3a;--bar:#338ced;--good-ink:#53c556}}
:root[data-theme="dark"]{color-scheme:dark;--page:#0f0f0e;--surface:#1a1a19;--ink:#eeeeec;--ink-2:#9e9d98;--hair:#2f2f2d;--axis:#4a4946;
--ring:rgba(255,255,255,.10);--accent:#6aabf1;--hover:rgba(255,255,255,.05);--s0:#5a5a5a;--s1:#e9a826;--s2:#7fb6f2;--s3:#2a6fc9;--s4:#1f9a3a;--bar:#338ced;--good-ink:#53c556}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--page);color:var(--ink);font:14px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none}
.shell{display:grid;grid-template-columns:248px 1fr;min-height:100vh}
aside{position:sticky;top:0;height:100vh;padding:24px 16px;border-right:1px solid var(--hair);background:var(--surface);display:flex;flex-direction:column;gap:24px}
.brand{font-weight:500;font-size:13px;color:var(--ink-2);padding:0 8px}
.client{font-size:16px;font-weight:600;padding:0 8px;line-height:1.3}
.tag{display:inline-block;margin:8px 8px 0;font-size:12px;color:var(--ink-2);border:1px solid var(--hair);border-radius:4px;padding:0 6px}
nav{display:flex;flex-direction:column;gap:2px}
nav a{color:var(--ink-2);padding:6px 8px;border-radius:8px;transition:background-color .15s ease,color .15s ease;font-size:13px}
nav a:hover{background:var(--hover);color:var(--ink)}
nav a.on{color:var(--ink);background:var(--hover);font-weight:600}
.side-foot{margin-top:auto;display:flex;flex-direction:column;gap:6px}
button{font:inherit;font-size:12px;color:var(--ink);background:var(--surface);border:1px solid var(--hair);border-radius:8px;padding:4px 12px;cursor:pointer;transition:background-color .15s ease}
button:hover{background:var(--hover)}
main{padding:32px 40px 64px;max-width:1440px;width:100%;min-width:0}
header.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:24px}
.nowrap{white-space:nowrap}
.scroll table{min-width:760px}
h1{font-size:24px;font-weight:600;margin:0;letter-spacing:-.01em}
.meta{color:var(--ink-2);font-size:13px}
section{margin:0 0 40px;scroll-margin-top:16px}
h2{font-size:16px;font-weight:600;margin:0 0 4px}
.sub{color:var(--ink-2);font-size:13px;margin:0 0 16px;max-width:760px}
.card{background:var(--surface);border:1px solid var(--ring);border-radius:12px;padding:20px 24px}
.tiles{display:grid;grid-template-columns:repeat(var(--n,4),minmax(0,1fr));gap:12px;margin-bottom:12px}
.tile .lbl{font-size:12px;color:var(--ink-2)}
.tile .val{font-size:28px;font-weight:600;letter-spacing:-.02em;line-height:1.2;margin-top:4px}
.tile .val small{font-size:15px;font-weight:500;color:var(--ink-2);margin-left:2px}
.tile .hint{font-size:12px;color:var(--ink-2);margin-top:2px}
.split{display:grid;grid-template-columns:1.35fr 1fr;gap:12px}
.legend{display:flex;flex-wrap:wrap;gap:16px;font-size:12px;color:var(--ink-2);margin-bottom:14px}
.legend i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.row{display:grid;grid-template-columns:170px 1fr 56px;align-items:center;gap:16px;padding:8px 0}
.row .name{font-size:13px}
.row .num{text-align:right;font-variant-numeric:tabular-nums;font-size:13px;font-weight:600}
.stack{display:flex;gap:2px;height:12px}
.stack span{display:block;height:100%;min-width:2px}
.stack span:first-child{border-radius:4px 0 0 4px}.stack span:last-child{border-radius:0 4px 4px 0}
.stack span:only-child{border-radius:4px}
.track{position:relative;height:12px;background:var(--hair);border-radius:4px}
.fill{position:absolute;inset:0 auto 0 0;background:var(--bar);border-radius:4px}
.cnt{font-size:12px;color:var(--ink-2);grid-column:2;margin-top:-4px}
details{margin-top:12px}
summary{cursor:pointer;color:var(--accent);font-size:12px}
table{width:100%;border-collapse:collapse;font-size:13px}
th{text-align:left;font-weight:600;color:var(--ink-2);font-size:12px;padding:8px 12px;border-bottom:1px solid var(--hair);background:var(--surface);position:sticky;top:0}
td{padding:8px 12px;border-bottom:1px solid var(--hair);vertical-align:top}
tr:last-child td{border-bottom:0}
tbody tr:hover td{background:var(--hover)}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
.mono{font-variant-numeric:tabular-nums;white-space:nowrap}
.scroll{max-height:520px;overflow:auto;border-radius:12px}
.pill{display:inline-flex;align-items:center;gap:6px;font-size:12px;white-space:nowrap}
.sw{width:9px;height:9px;border-radius:2px;display:inline-block}
.cat svg{width:14px;height:14px;flex:none}
.prio{font-weight:600;font-size:12px;font-variant-numeric:tabular-nums}
.p1{color:var(--crit)}
.tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px}
.seg{display:inline-flex;border:1px solid var(--hair);border-radius:8px;overflow:hidden}
.seg button{border:0;border-radius:0;border-right:1px solid var(--hair)}
.seg button:last-child{border-right:0}
.seg button.on{background:var(--ink);color:var(--surface)}
select,input[type=search]{font:inherit;font-size:13px;color:var(--ink);background:var(--surface);border:1px solid var(--hair);border-radius:8px;padding:4px 8px}
input[type=search]{min-width:220px}
.count{margin-left:auto;font-size:12px;color:var(--ink-2)}
ul.due{list-style:none;margin:0;padding:0}
ul.due li{display:grid;grid-template-columns:auto 1fr auto;gap:12px;padding:8px 0;border-bottom:1px solid var(--hair);font-size:13px}
ul.due li:last-child{border-bottom:0}
.muted{color:var(--ink-2)}
#tip{position:fixed;pointer-events:none;background:var(--ink);color:var(--surface);font-size:12px;padding:4px 8px;border-radius:8px;opacity:0;transition:opacity .08s;z-index:9;max-width:260px}
.rings{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:12px}
.ring{text-align:center;padding:16px 12px}
.ring svg{width:112px;height:112px;display:block;margin:0 auto 6px}
.ring .rl{font-size:13px;font-weight:600}.ring .rs{font-size:12px;color:var(--ink-2)}
.g2{display:grid;grid-template-columns:1fr 1.4fr;gap:12px;margin-top:12px}
.chart svg{width:100%;height:auto;max-height:250px;display:block;overflow:visible}
.chart text{fill:var(--ink-2);font-size:11px;font-variant-numeric:tabular-nums}
.chart text.v{fill:var(--ink);font-weight:600;font-size:12px}
.donut{display:flex;gap:24px;align-items:center;flex-wrap:wrap}
.donut svg{width:170px;height:170px;flex:none}
.donut ul{list-style:none;margin:0;padding:0;font-size:13px;flex:1;min-width:170px}
.donut li{display:grid;grid-template-columns:14px 1fr auto;gap:8px;align-items:center;padding:4px 0}
.donut li b{font-variant-numeric:tabular-nums}
.hit{fill:transparent;cursor:default}
.summary{margin-bottom:12px}
.summary ul{margin:8px 0 0;padding-left:18px}.summary li{margin:4px 0;font-size:14px;max-width:900px}
.heats{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.heats h3{font-size:13px;font-weight:600;margin:0 0 8px}
.heat{display:grid;grid-template-columns:minmax(64px,auto) repeat(4,1fr);gap:4px}
.heat .hc{aspect-ratio:1.5;border-radius:4px;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:16px;color:var(--ink);font-variant-numeric:tabular-nums}
.heat .ax{font-size:11px;color:var(--ink-2);display:flex;align-items:center;justify-content:flex-end;text-align:right;padding-right:6px;line-height:1.2}
.heat .ax.t{justify-content:flex-start;padding:0 0 4px}
.ax.b{font-size:11px;color:var(--ink-2);text-align:center;padding-top:4px;line-height:1.2;justify-content:center}
@media (max-width:1100px){.heats{grid-template-columns:1fr}}
.tl{list-style:none;margin:6px 0 0;padding:0;position:relative}
.tl::before{content:"";position:absolute;left:101px;top:6px;bottom:6px;width:2px;background:var(--hair)}
.tl li{display:grid;grid-template-columns:86px 32px 1fr;align-items:center;padding:4px 0;font-size:13px}
.tl .td{font-variant-numeric:tabular-nums;font-weight:600;text-align:right;padding-right:4px}
.tl .tdot{width:12px;height:12px;border-radius:50%;margin:0 auto;position:relative;z-index:1;border:2px solid var(--surface);background:var(--bar)}
.tl .past{color:var(--ink-2)}.tl .past .tdot{background:var(--axis)}.tl .past .td{font-weight:400}
.tl .tgt .tdot{background:var(--good)}.tl .tgt{font-weight:600}
.tl .now{color:var(--accent);font-weight:600}.tl .now .tdot{background:var(--surface);border-color:var(--accent);box-shadow:0 0 0 3px color-mix(in srgb,var(--accent) 20%,transparent)}
.incbar{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;margin:4px 0 12px;font-size:13px}
.incbar input[type=datetime-local]{font:inherit;padding:4px 6px;border:1px solid var(--hair);border-radius:6px;background:var(--surface);color:var(--ink);margin-left:6px}
.chkb{display:flex;gap:6px;align-items:center;cursor:pointer}
.clk .duel{font-size:12px;color:var(--ink-2);margin-top:3px}.clk .duel .late{color:var(--crit);font-weight:600}
.clk button.prep,.incbtn button,.incbtn .btn{font:inherit;font-size:12px;padding:4px 10px;border:1px solid var(--hair);border-radius:6px;background:var(--surface);color:var(--ink);cursor:pointer;text-decoration:none;display:inline-block}
.clk button.prep{margin-top:6px}.clk button.prep:hover,.incbtn button:hover,.incbtn .btn:hover{border-color:var(--accent);color:var(--accent)}
#incD{border:1px solid var(--hair);border-radius:12px;background:var(--surface);color:var(--ink);width:min(640px,92vw);padding:20px}
#incD::backdrop{background:rgba(0,0,0,.45)}#incD textarea{width:100%;box-sizing:border-box;font:13px/1.5 ui-monospace,Consolas,monospace;border:1px solid var(--hair);border-radius:8px;padding:10px;background:var(--bg,var(--surface));color:var(--ink)}
.incbtn{display:flex;gap:8px;justify-content:flex-end;margin-top:10px;flex-wrap:wrap}
@media print{.incbar,.clk button.prep{display:none}}
.vbars{display:flex;gap:28px;align-items:flex-end;height:150px}.vb{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:12px}.vbt{height:100px;width:44px;display:flex;align-items:flex-end}.vbf{width:100%;background:var(--bar);border-radius:4px 4px 0 0;display:flex;align-items:flex-end;overflow:hidden}.vbx{width:100%;background:var(--crit);border-top:2px solid var(--surface)}.sw{display:inline-block;width:10px;height:10px;border-radius:2px;background:var(--bar);margin:0 4px 0 10px;vertical-align:-1px}.sw.sx{background:var(--crit);margin-left:0}
.aud{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px}.audc{border:1px solid var(--hair);border-radius:8px;padding:12px 16px}.audc .lbl{font-size:12px;color:var(--ink-2)}.audv{font-size:22px;font-weight:600;margin:2px 0}.audc.ok .audv{color:var(--good)}.audc.no .audv{color:var(--crit)}.audc ul{margin-top:8px}
.ref{font-family:var(--mono);font-size:12px;font-weight:500;color:var(--ink);background:var(--hover);border:1px solid var(--hair);border-radius:4px;padding:0 4px;white-space:nowrap}
.hero{display:grid;grid-template-columns:208px minmax(0,1fr);gap:32px;align-items:center;margin-bottom:12px}
.hero .ring{border:0;padding:0;background:none}.hero .ring svg{width:176px;height:176px}.hero .ring .rl{font-size:16px}
.fwl .fr{display:grid;grid-template-columns:168px minmax(0,1fr) 64px;column-gap:16px;align-items:center;padding:8px 0;border-bottom:1px solid var(--hair)}
.fwl .fr:last-child{border-bottom:0}.fwl .name{font-size:13px;font-weight:500}.fwl .fs{grid-column:2/4;font-size:12px;margin-top:4px}
.fwl .track{height:8px}.fwl .fill{background:var(--ink-2)}.fwl .num{text-align:right;font-variant-numeric:tabular-nums;font-weight:600;font-size:13px}
@media (max-width:1100px){.tiles{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:800px){.hero{grid-template-columns:1fr}.tiles{grid-template-columns:repeat(2,minmax(0,1fr))}.fwl .fr{grid-template-columns:120px minmax(0,1fr) 56px}}
.card[style*="padding:0"]{overflow-x:auto}
.capd{color:var(--warn-ink,#9a6700);font-weight:600}
.clocks{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
.clk{display:grid;grid-template-columns:74px 1fr;gap:12px;align-items:center;font-size:13px;border:1px solid var(--hair);border-radius:12px;padding:8px 12px}
.clk .cv{font-size:15px;font-weight:600;text-align:center;border-radius:6px;padding:6px 2px;background:var(--hover);font-variant-numeric:tabular-nums}
.clk .cv.urgent{background:color-mix(in srgb,var(--crit) 14%,var(--surface));color:var(--crit)}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{display:flex;flex-direction:column;gap:1px;border:1px solid var(--hair);border-radius:8px;padding:8px 12px;background:var(--page)}
.chip span{font-size:11px;color:var(--ink-2)}.chip b{font-size:13px;font-weight:600}
.drv{margin:12px 0 0;font-size:13px}
.types{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:12px}
.tcol .th{display:flex;align-items:center;gap:8px;font-weight:600;font-size:13px;padding-bottom:10px;border-bottom:1px solid var(--hair);margin-bottom:4px}
.tcol .th svg{width:18px;height:18px;color:var(--accent)}.tcol .th b{margin-left:auto;font-size:22px;font-weight:600}
.ti{padding:9px 0;border-bottom:1px solid var(--hair)}.ti:last-child{border-bottom:0}
.tn{font-weight:600;font-size:13px}.tw{font-size:12.5px;margin-top:2px}.tr{font-size:11.5px;color:var(--ink-2);margin-top:3px}
.chk{font-size:10.5px;font-weight:600;border:1px solid var(--warn);border-radius:4px;padding:0 5px;margin-left:4px;color:var(--ink)}
ul.na{list-style:none;padding:0;margin:8px 0 0;font-size:12.5px}ul.na li{padding:5px 0;border-bottom:1px solid var(--hair)}ul.na li:last-child{border-bottom:0}
.stepper{display:grid;list-style:none;padding:4px 0 0;margin:0;min-width:860px}
.stepper li{text-align:center;position:relative;padding:0 4px}
.stepper li:not(:first-child)::before{content:"";position:absolute;top:15px;right:50%;width:100%;height:2px;background:var(--hair)}
.stepper li.st-done::before{background:var(--good)}
.stepper .dot{width:32px;height:32px;border-radius:50%;margin:0 auto 8px;display:flex;align-items:center;justify-content:center;font-weight:600;font-size:13px;position:relative;z-index:1;background:var(--surface);border:2px solid var(--axis);color:var(--ink-2)}
.st-done .dot{background:var(--good);border-color:var(--good);color:#fff}
.st-next .dot{border-color:var(--accent);color:var(--accent);box-shadow:0 0 0 5px color-mix(in srgb,var(--accent) 18%,transparent)}
.st-skip .dot{border-style:dashed;opacity:.55}.st-skip .sl{opacity:.55}
.stepper .st-open .dot{border-color:var(--warn);background:var(--warn);color:#1a1a1a}.stepper .st-open .ss{color:var(--ink);font-weight:600}
.stepper .sl{font-size:12px;font-weight:600;line-height:1.3}.stepper .ss{font-size:11px;color:var(--ink-2);margin-top:2px}
.nextbox{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;margin-top:16px;padding:12px 16px;border-radius:8px;background:color-mix(in srgb,var(--accent) 8%,var(--surface));font-size:13px}
.nextbox code{font:12px var(--mono);background:var(--surface);border:1px solid var(--hair);border-radius:6px;padding:5px 8px}
@media (max-width:1000px){.types{grid-template-columns:1fr}}
@media (max-width:900px){.g2{grid-template-columns:1fr}}
.wf{transform-box:fill-box;transform-origin:50% 100%}
@media (prefers-reduced-motion:no-preference){
.anim .stack,.anim .fill{transition:clip-path .7s cubic-bezier(.2,.7,.2,1)}
.anim section:not(.in) .stack,.anim section:not(.in) .fill{clip-path:inset(0 100% 0 0)}
.anim .stack,.anim .fill{clip-path:inset(0 0 0 0)}
.anim .arc{transition:stroke-dashoffset .7s cubic-bezier(.2,.7,.2,1)}
.anim section:not(.in) .arc{stroke-dashoffset:var(--L)}
.anim .sline{stroke-dasharray:1;transition:stroke-dashoffset .9s cubic-bezier(.2,.7,.2,1)}
.anim section:not(.in) .sline{stroke-dashoffset:1}
.anim .sfade{transition:opacity .4s cubic-bezier(.2,.7,.2,1) .6s}
.anim section:not(.in) .sfade{opacity:0}
.anim .wf{transition:transform .7s cubic-bezier(.2,.7,.2,1)}
.anim .wf:nth-of-type(2){transition-delay:.25s}.anim .wf:nth-of-type(3){transition-delay:.5s}
.anim section:not(.in) .wf{transform:scaleY(0)}
}
@media print{.anim section,.anim section *{opacity:1!important;transform:none!important;clip-path:none!important;stroke-dashoffset:0!important}}
footer{color:var(--ink-2);font-size:12px;border-top:1px solid var(--hair);padding-top:14px;max-width:820px}
@media (max-width:900px){.shell{grid-template-columns:1fr}aside{position:static;height:auto}.split{grid-template-columns:1fr}main{padding:20px}}
@media print{aside,.tools,details summary,#tip,.noprint{display:none!important}.shell{display:block}main{padding:0;max-width:none}
.scroll{max-height:none;overflow:visible}section{break-inside:avoid-page}.card{border-color:#ccc}body{background:#fff}}
@media (forced-colors:active){.stack span,.fill,.sw{forced-color-adjust:none}}
</style>
</head>
<body>
<div class="shell">
<aside>
  <div class="brand" id="brand"></div>
  <div><div class="client" id="client"></div><span class="tag" id="ftag" hidden></span></div>
  <nav id="nav"></nav>
  <div class="side-foot noprint"><button id="theme"></button><button id="print"></button></div>
</aside>
<main id="main"></main>
</div>
<div id="tip" role="tooltip"></div>
<script id="data" type="application/json">__DATA__</script>
<script>
(function(){
const D=JSON.parse(document.getElementById('data').textContent), S=D.s;
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt=n=>{const v=Number(n).toFixed(1);return D.lang==='fr'?v.replace('.',','):v;};
const CL=D.lang==='fr'?' : ':': ';
const SW=['var(--s0)','var(--s1)','var(--s2)','var(--s3)','var(--s4)'];
const sw=s=>SW[D.stages.indexOf(s)]||'transparent';
const stLabel=s=>D.status_label[s]||s;
const days=(a,b)=>Math.round((new Date(a)-new Date(b))/864e5);
const ICON={prohibited:'<svg viewBox="0 0 16 16"><circle cx="8" cy="8" r="7" fill="var(--crit)"/><path d="M5 5l6 6M11 5l-6 6" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></svg>',
 high:'<svg viewBox="0 0 16 16"><path d="M8 1.5L15 14H1z" fill="var(--serious)"/><path d="M8 6v3.5" stroke="#0b0b0b" stroke-width="1.6" stroke-linecap="round"/><circle cx="8" cy="11.6" r=".9" fill="#0b0b0b"/></svg>',
 limited:'<svg viewBox="0 0 16 16"><circle cx="8" cy="8" r="7" fill="var(--warn)"/><path d="M8 7.2v4" stroke="#0b0b0b" stroke-width="1.6" stroke-linecap="round"/><circle cx="8" cy="4.9" r=".9" fill="#0b0b0b"/></svg>',
 minimal:'<svg viewBox="0 0 16 16"><circle cx="8" cy="8" r="7" fill="var(--good)"/><path d="M4.8 8.2l2.1 2.1 4.3-4.4" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'};
const sections=[], M=document.getElementById('main');
document.getElementById('brand').textContent=S.title;
document.getElementById('client').textContent=D.client;
if(D.fictional){const t=document.getElementById('ftag');t.hidden=false;t.textContent=S.fictional;}
function add(id,inner){sections.push(id);M.insertAdjacentHTML('beforeend',`<section id="${id}">${inner}</section>`);}
M.insertAdjacentHTML('beforeend',`<header class="top"><div><h1>${esc(D.client)}</h1><div class="meta">${esc(S.title)}</div></div>
<div class="meta">${esc(S.report_date)}${CL}<span class="mono">${esc(D.date)}</span><br>${esc(S.prepared)}</div></header>`);

// client profile (from the scoping questionnaire)
const ICT={law:'<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"><path d="M8 1.5L14.5 5h-13z"/><path d="M2.5 6.5h11M4 6.5v6M8 6.5v6M12 6.5v6M1.5 13.5h13"/></svg>',
 contract:'<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"><path d="M3.5 1.5h6l3 3v10h-9z"/><path d="M9.5 1.5v3h3M5.5 8h5M5.5 10.5h5"/></svg>',
 chosen:'<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"><path d="M8 1.8l1.9 3.9 4.3.6-3.1 3 .7 4.3L8 11.6l-3.8 2 .7-4.3-3.1-3 4.3-.6z"/></svg>'};
if(D.profile){const P=D.profile,L=P.labels,A=P.answers;
 const chips=[['country',L.country],['sector',L.sector],['employees',L.employees],['languages',A.languages],['ai',L.ai],['goal',L.goal],['target_date',A.target_date]].filter(x=>x[1]);
 add('profile',`<h2>${esc(S.prof_title)}</h2><p class="sub">${esc(S.prof_sub)}</p>
 <div class="card"><div class="chips">${chips.map(c=>`<div class="chip"><span>${esc(S.prof_keys[c[0]])}</span><b>${esc(c[1])}</b></div>`).join('')}</div>${A.driver?`<p class="drv"><span class="muted">${esc(S.trigger)}${CL}</span>${esc(A.driver)}</p>`:''}</div>
 <div class="types">${['law','contract','chosen'].map(t=>{const xs=P.applies.filter(x=>x.type===t);
  return `<div class="card tcol"><div class="th">${ICT[t]}<span>${esc(S.types[t])}</span><b>${xs.length}</b></div>${xs.map(x=>`<div class="ti"><div class="tn">${esc(x.name)}${x.check?` <span class="chk">${esc(S.to_confirm)}</span>`:''}</div><div class="tw">${esc(x.why)}</div>${x.regulator||x.when?`<div class="tr">${esc([x.regulator,x.when].filter(Boolean).join(' · '))}</div>`:''}</div>`).join('')||'<p class="muted">-</p>'}</div>`;}).join('')}</div>
 <div class="g2"><div class="card"><h2>${esc(S.regs)}</h2><div class="chips" style="margin-top:10px">${P.regulators.map(r=>`<div class="chip"><b>${esc(r)}</b></div>`).join('')}</div></div>
 ${P.na.length?`<div class="card"><h2>${esc(S.na_title)}</h2><ul class="na">${P.na.map(x=>`<li><b>${esc(x.name)}</b> <span class="muted">${esc(x.why)}</span></li>`).join('')}</ul></div>`:''}</div>`);}

// overview
const K=D.kpi, tiles=[];
if(K.iso) tiles.push([S.readiness,`${fmt(K.iso.pct)}<small>%</small>`,S.of_req.replace('{n}',K.iso.n)]);
tiles.push([S.p1,`${K.p1}`,S.p1_sub]);
if(K.docs) tiles.push([S.docs,`${K.docs.ok}<small>/ ${K.docs.n}</small>`,S.docs_sub.replace('{n}',K.docs.n)]);
if(K.aims) tiles.push([S.aims,`${fmt(K.aims.pct)}<small>%</small>`,S.of_req.replace('{n}',K.aims.n)]);
if(K.ai) tiles.push([S.ai_high,`${K.ai.p+K.ai.h}`,S.ai_high_sub.replace('{p}',K.ai.p).replace('{h}',K.ai.h)]);
if(K.sup) tiles.push([S.sup_t1,`${K.sup.t1}`,S.sup_t1_sub.replace('{r}',K.sup.res)]);
const today=new Date(Date.now()-new Date().getTimezoneOffset()*6e4).toISOString().slice(0,10), ref=today>D.date?today:D.date, late=D.actions.filter(a=>a.due<ref);
tiles.splice(Math.min(2,tiles.length),0,[S.late,`<span style="color:${late.length?'var(--crit)':'inherit'}">${late.length}</span>`,S.late_sub.replace('{d}',ref)]);
const sumL=[];
if(K.iso){const ev=D.themes.reduce((a,t)=>a+(t.counts.evidenced||0),0);sumL.push(S.sum_iso.replace('{c}',esc(D.client)).replace('{p}',fmt(K.iso.pct)).replace('{e}',ev).replace('{n}',K.iso.n));}
const p1s=D.actions.filter(a=>a.priority==='P1');
sumL.push(p1s.length?S.sum_p1.replace('{k}',p1s.length).replace('{d}',esc(p1s.map(a=>a.due).sort().pop())):S.sum_p1_none);
{const th=D.themes.filter(t=>t.applicable).sort((a,b)=>a.pct-b.pct);if(th.length>1){const lo=th[0],hi=th[th.length-1];sumL.push(S.sum_weak.replace('{t}',esc(lo.name)).replace('{p}',fmt(lo.pct)).replace('{s}',esc(hi.name)).replace('{q}',fmt(hi.pct)));}}
sumL.push(late.length?S.sum_late.replace('{k}',late.length):S.sum_late_none);
const VX=D.vuln&&D.vuln.scan?D.vuln.scan.items.filter(v=>v.exploited):[];if(VX.length)sumL.unshift(S.sum_vuln.replace('{k}',VX.length).replace('{d}',Math.min(...VX.map(v=>v.fix_within_days))));
if(D.audit)sumL.push(S.sum_audit.replace('{a}',D.audit.s1.ready?S.au_ready:S.au_not).replace('{b}',D.audit.s2.ready?S.au_ready:S.au_not));
const FR=D.fresh||{expired:[],soon:[],undated:0},EX=D.exc||[],EXX=EX.filter(e=>e.state==='expired');if(EXX.length)sumL.push(S.sum_exc.replace('{k}',EXX.length));if(FR.expired.length)sumL.push(S.sum_fresh.replace('{k}',FR.expired.length).replace('{p}',fmt(FR.pct_if)));
if(D.suppliers&&D.suppliers.some(x=>x.risks)) sumL.push(S.sum_sup.replace('{b}',D.suppliers.reduce((a,x)=>a+x.high_risks,0)).replace('{a}',D.suppliers.reduce((a,x)=>a+x.residual_high,0)));
if(K.ai&&K.ai.p+K.ai.h) sumL.push(S.sum_ai.replace('{k}',K.ai.p+K.ai.h));
const soon=D.actions.filter(a=>days(a.due,D.date)<=30).slice(0,6);
add('overview',`<div class="card summary"><h2>${esc(S.sum_title)}</h2><ul>${sumL.map(l=>`<li>${l}</li>`).join('')}</ul></div><div class="tiles" style="--n:${Math.min(tiles.length,6)}">${tiles.map(t=>`<div class="card tile"><div class="lbl">${esc(t[0])}</div><div class="val">${t[1]}</div><div class="hint">${esc(t[2])}</div></div>`).join('')}</div>
<div class="card"><h2>${esc(S.next)}</h2>${soon.length?`<ul class="due">${soon.map(a=>`<li><span class="prio ${a.priority==='P1'?'p1':''}">${a.priority}</span>
<span><span class="ref">${esc(a.id)}</span> ${esc(a.requirement)}<br><span class="muted">${esc(a.action)}</span></span>
<span class="mono muted">${esc(a.owner||S.to_assign)} · ${esc(a.due)}</span></li>`).join('')}</ul>`:`<p class="muted">${esc(S.none_due)}</p>`}</div>`+(FR.expired.length||FR.soon.length||FR.undated?`<div class="card"><h2>${esc(S.fr_title)}</h2><p class="sub">${esc(S.fr_sub)}</p><ul class="due">${[...FR.expired.map(x=>[x,1]),...FR.soon.map(x=>[x,0])].map(([x,e])=>`<li><span class="prio ${e?'p1':''}">${esc(e?S.fr_exp:S.fr_soon)}</span><span><span class="ref">${esc(x.id)}</span> ${esc(D.lang==='fr'?x.req_fr:x.req)}</span><span class="mono muted">${esc(x.owner||S.to_assign)} · ${esc(S.fr_on)} ${esc(x.date)}</span></li>`).join('')}</ul>${FR.undated?`<p class="muted">${esc(S.fr_undated.replace('{n}',FR.undated))}</p>`:''}</div>`:'')+(D.audit?`<div class="card"><h2>${esc(S.au_title)}</h2><p class="sub">${esc(S.au_sub.replace('{d}',D.audit.date))}</p><div class="aud">${[D.audit.s1,D.audit.s2].map((v,i)=>`<div class="audc ${v.ready?'ok':'no'}"><div class="lbl">${esc(S.au_s[i])}</div><div class="audv">${esc(v.ready?S.au_ready:S.au_not)}</div><div class="muted" style="font-size:12px">${esc(S.au_cnt.replace('{o}',v.ok).replace('{n}',v.n))} · ${esc(S.au_n.replace('{b}',v.blockers).replace('{w}',v.watch))}</div><ul class="due">${D.audit.todo.filter(c=>c.stage===i+1).sort((a,b)=>(a.level==='blocker'?0:1)-(b.level==='blocker'?0:1)).slice(0,4).map(c=>`<li><span class="prio ${c.level==='blocker'?'p1':''}">${esc(c.level==='blocker'?S.au_blk:S.au_watch)}</span><span><span class="ref">${esc(c.ref)}</span> <b>${esc(c.what)}</b><br><span class="muted">${esc(c.fix)}</span></span></li>`).join('')}</ul></div>`).join('')}</div></div>`:'')+(EX.length?`<div class="card"><h2>${esc(S.ex_title)}</h2><p class="sub">${esc(S.ex_sub)}</p><ul class="due">${EX.slice().sort((a,b)=>a.expires.localeCompare(b.expires)).map(e=>`<li><span class="prio ${e.state==='expired'?'p1':''}">${esc(S.ex_state[e.state])}</span><span><b>${esc(e.id)}</b> <span class="ref">${esc(e.control)}</span> ${esc(e.rule)}<br><span class="muted">${esc(e.compensating)}</span></span><span class="mono muted">${esc(e.owner)} · ${esc(S.ex_until)} ${esc(e.expires)}</span></li>`).join('')}</ul></div>`:''));

// engagement steps, in order
if(D.steps&&D.steps.length){const nx=D.steps.find(x=>x.next);
 add('steps',`<h2>${esc(S.steps_title)}</h2><p class="sub">${esc(S.steps_sub)}</p><div class="card"><div style="overflow-x:auto"><ol class="stepper" style="grid-template-columns:repeat(${D.steps.length},1fr)">${D.steps.map((x,i)=>`<li class="st-${x.state}" data-tip="${esc(x.gives)}"><div class="dot">${x.state==='done'?'✓':x.state==='open'?'!':i+1}</div><div class="sl">${esc(x.title)}</div><div class="ss">${esc(S.st[x.state])}</div></li>`).join('')}</ol></div>
 ${nx?`<div class="nextbox"><div><b>${esc(nx.state==='open'?S.st.open:S.st.next)}${CL}${esc(nx.title)}</b><div class="muted">${esc(nx.gives)}</div></div><code>${esc(nx.command)}</code></div>`:''}</div>`);}

// progress over time
function progress(){const H=D.history.filter(h=>h.iso!=null);const W=560,Ht=210,ml=34,mr=24,mt=26,mb=28,pw=W-ml-mr,ph=Ht-mt-mb;
 const t0=new Date(H[0].date),span=(new Date(H[H.length-1].date)-t0)||1,X=d=>ml+(new Date(d)-t0)/span*pw,Y=v=>mt+ph-v/100*ph;
 const pts=H.map(h=>`${X(h.date)},${Y(h.iso)}`).join(' '),gain=H[H.length-1].iso-H[0].iso;
 return `<svg viewBox="0 0 ${W} ${Ht}" role="img" aria-label="${esc(S.prog_title)}">${[0,50,100].map(v=>`<line x1="${ml}" x2="${W-mr}" y1="${Y(v)}" y2="${Y(v)}" stroke="${v?'var(--hair)':'var(--axis)'}"/><text x="${ml-6}" y="${Y(v)+4}" text-anchor="end">${v}%</text>`).join('')}
 <polygon class="sfade" points="${X(H[0].date)},${Y(0)} ${pts} ${X(H[H.length-1].date)},${Y(0)}" fill="var(--bar)" fill-opacity=".1"/>
 <polyline class="sline" pathLength="1" points="${pts}" fill="none" stroke="var(--bar)" stroke-width="2" stroke-linejoin="round"/>
 <g class="sfade">${H.map((h,i)=>`<circle cx="${X(h.date)}" cy="${Y(h.iso)}" r="4.5" fill="var(--bar)" stroke="var(--surface)" stroke-width="2"/>${H.length<=8?`<text class="v" x="${X(h.date)}" y="${Y(h.iso)-10}" text-anchor="${i===H.length-1?'end':i?'middle':'start'}">${fmt(h.iso)}%</text>`:''}<circle class="hit" cx="${X(h.date)}" cy="${Y(h.iso)}" r="12" data-tip="${esc(S.prog_tip.replace('{d}',h.date).replace('{p}',fmt(h.iso)).replace('{k}',h.p1??'-'))}"/>`).join('')}</g>
 ${H.map((h,i)=>H.length<=6||i===0||i===H.length-1?`<text x="${X(h.date)}" y="${Ht-8}" text-anchor="${i===H.length-1?'end':i?'middle':'start'}">${esc(h.date)}</text>`:'').join('')}
 <text class="v sfade" x="${ml}" y="12" text-anchor="start" style="fill:var(--good-ink)">${gain>=0?'+':''}${fmt(gain)} pts ${esc(S.since)} ${esc(H[0].date)}</text></svg>`;}

// at a glance: the key figures as charts for non-technical readers
function ring(pct,label,sub){const r=46,C=2*Math.PI*r,v=Math.max(0,Math.min(100,pct)),L=v/100*C;
 return `<div class="card ring" data-tip="${esc(label)}: ${fmt(v)}%"><svg viewBox="0 0 120 120" role="img" aria-label="${esc(label)}: ${fmt(v)}%"><circle cx="60" cy="60" r="${r}" fill="none" stroke="var(--hair)" stroke-width="12"/>${L>0?`<circle class="arc" style="--L:${L}" cx="60" cy="60" r="${r}" fill="none" stroke="var(--bar)" stroke-width="12" stroke-linecap="${v>95?'butt':'round'}" stroke-dasharray="${L} ${C}" transform="rotate(-90 60 60)"/>`:''}<text x="60" y="67" text-anchor="middle" style="font-size:21px;font-weight:600;fill:var(--ink)">${fmt(v)}%</text></svg><div class="rl">${esc(label)}</div><div class="rs">${esc(sub||'')}</div></div>`;}
function donut(counts,total){const r=60,C=2*Math.PI*r,segs=D.stages.filter(s=>counts[s]),gap=segs.length>1?2:0;let off=0;
 const arcs=segs.map(s=>{const len=counts[s]/total*C,a=`<circle cx="80" cy="80" r="${r}" fill="none" stroke="${sw(s)}" stroke-width="24" stroke-dasharray="${Math.max(len-gap,.5)} ${C}" stroke-dashoffset="${-off}" transform="rotate(-90 80 80)" data-tip="${esc(stLabel(s))}: ${counts[s]} / ${total} (${fmt(counts[s]/total*100)}%)"/>`;off+=len;return a;}).join('');
 return `<div class="donut"><svg viewBox="0 0 160 160" role="img" aria-label="${esc(S.status_mix)}">${arcs}<text x="80" y="82" text-anchor="middle" style="font-size:28px;font-weight:600;fill:var(--ink)">${total}</text><text x="80" y="100" text-anchor="middle" style="font-size:11px;fill:var(--ink-2)">${esc(S.reqs)}</text></svg>
 <ul>${D.stages.map(s=>`<li><span class="sw" style="background:${sw(s)}"></span><span>${esc(stLabel(s))}</span><b>${counts[s]} · ${fmt(counts[s]/total*100)}%</b></li>`).join('')}</ul></div>`;}
function steps(){const acts=D.actions.filter(a=>a.due).slice().sort((a,b)=>a.due<b.due?-1:a.due>b.due?1:0);if(!acts.length)return '';
 const by=[];acts.forEach(a=>{let l=by[by.length-1];if(!l||l.due!==a.due){l={due:a.due,k:0,p:0};by.push(l);}l.k++;if(a.priority==='P1')l.p++;});
 const W=560,H=220,ml=34,mr=14,mt=24,mb=28,pw=W-ml-mr,ph=H-mt-mb,n=acts.length,maxD=Math.round(Math.max(30,days(by[by.length-1].due,D.date))*1.12);
 const X=d=>ml+Math.max(0,d)/maxD*pw, Y=v=>mt+ph-v/n*ph;
 let t=0,tp=0,path=`M${X(0)},${Y(0)}`,dots='';
 by.forEach(b=>{const x=X(days(b.due,D.date));t+=b.k;tp+=b.p;path+=` H${x} V${Y(t)}`;
  dots+=`<circle cx="${x}" cy="${Y(t)}" r="4" fill="var(--bar)" stroke="var(--surface)" stroke-width="2"/><circle class="hit" cx="${x}" cy="${Y(t)}" r="11" data-tip="${esc(S.plan_tip.replace('{d}',b.due).replace('{k}',b.k).replace('{t}',t).replace('{p}',tp))}"/>`;});
 path+=` H${X(maxD)}`;
 const yt=[...new Set([0,Math.round(n/2),n])], st=maxD<=120?30:maxD<=365?90:180, xt=[];for(let d=0;d<=maxD;d+=st)xt.push(d);
 const u=D.lang==='fr'?' j':' d';
 return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(S.plan_title)}">${yt.map(v=>`<line x1="${ml}" x2="${W-mr}" y1="${Y(v)}" y2="${Y(v)}" stroke="${v?'var(--hair)':'var(--axis)'}"/><text x="${ml-6}" y="${Y(v)+4}" text-anchor="end">${v}</text>`).join('')}
 ${xt.map(d=>`<text x="${X(d)}" y="${H-8}" text-anchor="${d?'middle':'start'}">${d?'+'+d+u:esc(D.date)}</text>`).join('')}
 <path class="sfade" d="${path} V${Y(0)} Z" fill="var(--bar)" fill-opacity=".12"/><path class="sline" pathLength="1" d="${path}" fill="none" stroke="var(--bar)" stroke-width="2" stroke-linejoin="round"/><g class="sfade">${dots}</g>
 <text class="v sfade" x="${W-mr}" y="${Y(n)-10}" text-anchor="end">${n} ${esc(S.actions_word)}</text></svg>`;}
function waterfall(B,A){const W=420,H=210,mt=24,mb=28,ph=H-mt-mb,mx=Math.max(B,1),Y=v=>mt+ph-v/mx*ph,bw=76,xs=[50,172,294];
 const bar=(x,top,bot,fill,lbl,val)=>`<rect class="wf" x="${x}" y="${Y(top)}" width="${bw}" height="${Math.max(Y(bot)-Y(top),1)}" rx="4" fill="${fill}" data-tip="${esc(lbl)}: ${val}"/><text class="v" x="${x+bw/2}" y="${Y(top)-7}" text-anchor="middle">${val}</text><text x="${x+bw/2}" y="${H-8}" text-anchor="middle">${esc(lbl)}</text>`;
 const link=(x1,x2,v)=>`<line x1="${x1}" x2="${x2}" y1="${Y(v)}" y2="${Y(v)}" stroke="var(--axis)" stroke-dasharray="3 3"/>`;
 return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(S.risk_title)}"><line x1="30" x2="${W-20}" y1="${Y(0)}" y2="${Y(0)}" stroke="var(--axis)"/>
 ${bar(xs[0],B,0,'var(--bar)',S.risk_before,B)}${link(xs[0]+bw,xs[1],B)}${bar(xs[1],B,A,'var(--good)',S.risk_cut,B-A?'−'+(B-A):0)}${link(xs[1]+bw,xs[2],A)}${bar(xs[2],A,0,'var(--bar)',S.risk_after,A)}</svg>`;}
const LV={Low:'var(--good)',Medium:'var(--warn)',High:'var(--serious)',Critical:'var(--crit)'};
const lvOf=(l,i)=>{const v=l*i;return v>=12?'Critical':v>=8?'High':v>=4?'Medium':'Low';};
function heat(items,lk,ik,title){let h=`<div><h3>${esc(title)}</h3><div class="heat"><div class="ax t">${esc(S.imp)} ↑</div><div></div><div></div><div></div><div></div>`;
 for(let i=4;i>=1;i--){h+=`<div class="ax">${esc(S.imp_l[i-1])}</div>`;
  for(let l=1;l<=4;l++){const rs=items.filter(r=>r[lk]===l&&r[ik]===i),lv=lvOf(l,i),n=rs.length;
   const tip=`${S.lvl[lv]} · ${S.lik} ${l}, ${S.imp} ${i}`+(n?' · '+rs.map(r=>`${r.sup} ${r.id}: ${r.scenario.length>80?r.scenario.slice(0,78)+'…':r.scenario}`).join(' | '):'');
   h+=`<div class="hc" data-tip="${esc(tip)}" style="background:color-mix(in srgb,${LV[lv]} ${n?62:14}%,var(--surface))">${n||''}</div>`;}}
 h+=`<div></div>${S.lik_l.map(x=>`<div class="ax b">${esc(x)}</div>`).join('')}</div><div class="ax b" style="text-align:right">${esc(S.lik)} →</div></div>`;return h;}
{const fwl=[];const isoR=K.iso?ring(K.iso.pct,'ISO 27001',S.of_req.replace('{n}',K.iso.n)):'';
 D.coverage.forEach(c=>fwl.push([c.name,c.pct,S.fw_counts.replace('{m}',c.met).replace('{p}',c.partial).replace('{g}',c.gap)]));
 if(D.docs&&D.docs.total) fwl.push([S.docs_ring,D.docs.received/D.docs.total*100,S.docs_req_sub.replace('{r}',D.docs.received).replace('{n}',D.docs.total)]);
 if(D.questionnaires&&D.questionnaires.length){const q=D.questionnaires.reduce((a,x)=>a+x.questions,0),r=q-D.questionnaires.reduce((a,x)=>a+x.to_check,0);
  if(q) fwl.push([S.q_ready,r/q*100,S.q_ready_sub.replace('{r}',r).replace('{n}',q)]);}
 const hasH=D.history&&D.history.filter(h=>h.iso!=null).length>=2;
 const hero=(isoR||hasH)?`<div class="card hero" style="${isoR&&hasH?'':'grid-template-columns:1fr'}">${isoR}${hasH?`<div class="chart"><h2>${esc(S.prog_title)}</h2><p class="sub">${esc(S.prog_sub)}</p>${progress()}</div>`:''}</div>`:'';
 const fwList=fwl.length?`<div class="card"><h2>${esc(S.gl_more)}</h2><p class="sub">${esc(S.gl_more_sub)}</p><div class="fwl">${fwl.map(([n,p,sb])=>`<div class="fr" data-tip="${esc(n)}: ${fmt(p)}% · ${esc(sb)}"><div class="name">${esc(n)}</div><div class="track"><div class="fill" style="width:${Math.max(0,Math.min(100,p))}%"></div></div><div class="num">${fmt(p)}%</div><div class="muted fs">${esc(sb)}</div></div>`).join('')}</div></div>`:'';
 const cnt={};D.stages.forEach(s=>cnt[s]=D.themes.reduce((a,t)=>a+t.counts[s],0));const tot=D.stages.reduce((a,s)=>a+cnt[s],0);
 const row1=[tot?`<div class="card"><h2>${esc(S.status_mix)}</h2><p class="sub">${esc(S.iso_sub)}</p>${donut(cnt,tot)}</div>`:'',
  D.actions.length?`<div class="card chart"><h2>${esc(S.plan_title)}</h2><p class="sub">${esc(S.plan_sub)}</p>${steps()}</div>`:''].filter(Boolean);
 const CC={prohibited:'var(--crit)',high:'var(--serious)',limited:'var(--warn)',minimal:'var(--good)'};
 const row2=[],row3=[];
 if(D.actions.length){const own={};D.actions.forEach(a=>{const o=a.owner||S.to_assign;own[o]=own[o]||{p1:0,o:0};a.priority==='P1'?own[o].p1++:own[o].o++;});
  const ol=Object.entries(own).map(([n,v])=>({n,p1:v.p1,o:v.o,t:v.p1+v.o})).sort((a,b)=>b.t-a.t).slice(0,8),om=ol[0].t;
  row2.push(`<div class="card"><h2>${esc(S.owners_title)}</h2><p class="sub">${esc(S.owners_sub)}</p><div class="legend"><span><i style="background:var(--crit)"></i>P1</span><span><i style="background:var(--bar)"></i>${esc(S.owners_other)}</span></div>
  ${ol.map(x=>`<div class="row" style="grid-template-columns:120px 1fr 40px"><div class="name">${esc(x.n)}</div><div><div class="stack" style="width:${x.t/om*100}%" data-tip="${esc(x.n)}: ${x.t} (P1 ${x.p1})">${x.p1?`<span style="width:${x.p1/x.t*100}%;background:var(--crit)"></span>`:''}${x.o?`<span style="width:${x.o/x.t*100}%;background:var(--bar)"></span>`:''}</div></div><div class="num">${x.t}</div></div>`).join('')}</div>`);}
 if(D.suppliers&&D.suppliers.length){const B=D.suppliers.reduce((a,x)=>a+x.high_risks,0),A=D.suppliers.reduce((a,x)=>a+x.residual_high,0);
  const items=D.suppliers.flatMap(x=>(x.risk_items||[]).map(r=>({...r,sup:x.name})));
  if(B||A) row3.push(`<div class="card chart"><h2>${esc(S.risk_title)}</h2><p class="sub">${esc(S.risk_sub)}</p>${waterfall(B,A)}</div>`);
  if(items.length) row3.push(`<div class="card"><h2>${esc(S.heat_title)}</h2><p class="sub">${esc(S.heat_sub)}</p><div class="heats">${heat(items,'l','i',S.heat_before)}${heat(items,'rl','ri',S.heat_after)}</div>
  <div class="legend" style="margin:12px 0 0">${['Low','Medium','High','Critical'].map(l=>`<span><i style="background:${LV[l]}"></i>${esc(S.lvl[l])}</span>`).join('')}</div></div>`);}
 if(D.ai&&D.ai.length) row2.push(`<div class="card"><h2>${esc(S.ai_mix)}</h2><p class="sub">${esc(S.ai_sub)}</p>${Object.keys(CC).map(c=>{const k=D.ai.filter(a=>a.category===c).length;
  return `<div class="row" style="grid-template-columns:minmax(150px,auto) 1fr 40px"><div class="name"><span class="pill cat">${ICON[c]}${esc(S.cat[c])}</span></div><div class="track" data-tip="${esc(S.cat[c])}: ${k} / ${D.ai.length}"><div class="fill" style="width:${k/D.ai.length*100}%;background:${CC[c]}"></div></div><div class="num">${k}</div></div>`;}).join('')}</div>`);
 const grid=r=>r.length?`<div class="g2" style="${r.length===1?'grid-template-columns:1fr':''}">${r.join('')}</div>`:'';
 if(isoR||fwl.length||row1.length||row2.length||row3.length) add('glance',`<h2>${esc(S.glance)}</h2><p class="sub">${esc(S.glance_sub)}</p>${hero}${fwList}${grid(row1)}${grid(row2)}${grid(row3)}`);
}

// deadlines: regulatory calendar and incident clocks
if(D.profile&&(D.profile.calendar.length||D.profile.clocks.length)){const P=D.profile;
 const ev=P.calendar;let cal='',cut=ev.findIndex(e=>e.date>=today);if(cut<0)cut=ev.length;
 const row=e=>{const past=e.date<today,cls=e.kind==='target'?'tgt':past?'past':'soon';return `<li class="${cls}"><span class="td">${esc(e.date)}</span><span class="tdot"></span><span>${esc(e.event)}${e.confirm?` <span class="chk">${esc(S.to_confirm)}</span>`:''}</span></li>`;};
 if(ev.length) cal=`<ol class="tl">${ev.slice(0,cut).map(row).join('')}<li class="now"><span class="td">${esc(today)}</span><span class="tdot"></span><span>${esc(S.today)}</span></li>${ev.slice(cut).map(row).join('')}</ol>`;
 const fmtD=s=>s==null?S.clk_free:s===0?(D.lang==='fr'?'immédiat':'now'):s<=72*3600||s%86400?Math.round(s/3600)+' h':Math.round(s/86400)+(D.lang==='fr'?' j':' d');
 const cl=P.clocks.slice().sort((a,b)=>(a.secs==null)-(b.secs==null)||(a.secs||0)-(b.secs||0));
 add('deadlines',`<h2>${esc(S.dl_title)}</h2><div class="card"><h2>${esc(S.cal_title)}</h2><p class="sub">${esc(S.cal_sub)}</p>${cal}</div>
 <div class="card" style="margin-top:12px"><h2>${esc(S.clk_title)}</h2><p class="sub">${esc(S.clk_sub)}</p>
 <div class="incbar"><label>${esc(S.inc_when)} <input type="datetime-local" id="incT"></label>
 ${['personal','major','exploited'].filter(k=>cl.some(c=>c.cond===k)).map(k=>`<label class="chkb"><input type="checkbox" data-c="${k}" checked> ${esc(S['inc_'+k])}</label>`).join('')}</div>
 <div class="clocks" id="incL"></div></div>
 <dialog id="incD"><h2 id="incH"></h2><p class="muted">${esc(S.inc_note)}</p><textarea id="incX" rows="14"></textarea>
 <div class="incbtn"><button id="incCp">${esc(S.inc_copy)}</button><a id="incMl" class="btn">${esc(S.inc_mail)}</a><a id="incLk" class="btn" target="_blank" rel="noopener">${esc(S.inc_open)}</a><button id="incCl">${esc(S.inc_close)}</button></div></dialog>`);
 const pad=n=>String(n).padStart(2,'0'),loc=d=>`${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}T${pad(d.getHours())}:${pad(d.getMinutes())}`;
 const T=document.getElementById('incT');T.value=loc(new Date());
 const nice=d=>d.toLocaleString(D.lang==='fr'?'fr-FR':'en-GB',{weekday:'short',day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'});
 const left=ms=>{if(Math.abs(ms)<36e5)return D.lang==='fr'?'maintenant':'now';const a=Math.abs(ms),h=Math.round(a/36e5),t=h<48?h+' h':Math.round(h/24)+(D.lang==='fr'?' j':' d');return ms>=0?`${t} ${S.inc_left}`:`${t} ${S.inc_late}`;};
 let shown=[];
 const draw=()=>{const on=new Set([...document.querySelectorAll('.incbar [data-c]')].filter(x=>x.checked).map(x=>x.dataset.c));on.add('always');
  const t0=new Date(T.value);shown=cl.filter(c=>on.has(c.cond));const now=Date.now();
  document.getElementById('incL').innerHTML=shown.length?shown.map((c,i)=>{const due=c.secs==null?null:new Date(t0.getTime()+c.secs*1e3),ms=due?due-now:null;
   return `<div class="clk"><div class="cv ${c.secs!=null&&c.secs<=86400?'urgent':''}">${esc(fmtD(c.secs))}</div><div><b>${esc(c.fw)}</b> · ${esc(c.what)}<div class="muted">${esc(c.who)}</div>
   <div class="duel">${due?`${esc(S.inc_due)} ${esc(nice(due))} · <span class="${ms<0?'late':''}">${esc(left(ms))}</span>`:esc(c.note||'')}</div>
   <button class="prep" data-i="${i}">${esc(S.inc_prep)}</button></div></div>`;}).join(''):`<p class="muted">${esc(S.inc_none)}</p>`;};
 T.addEventListener('input',draw);document.querySelectorAll('.incbar [data-c]').forEach(x=>x.addEventListener('change',draw));draw();
 const dlg=document.getElementById('incD'),X=document.getElementById('incX');
 document.getElementById('incL').addEventListener('click',e=>{const b=e.target.closest('.prep');if(!b)return;const c=shown[+b.dataset.i];
  const det=nice(new Date(T.value)),title=`${c.fw} · ${c.what}`;
  X.value=[title,`→ ${c.who}`,'',...c.fields.map(f=>f.replace('{company}',D.client).replace('{detected}',det))].join('\n');
  document.getElementById('incH').textContent=title;
  const lk=document.getElementById('incLk');lk.style.display=c.link?'':'none';if(c.link)lk.href=c.link;
  document.getElementById('incMl').href='mailto:?subject='+encodeURIComponent(`${D.client} - ${title}`)+'&body='+encodeURIComponent(X.value);
  dlg.showModal();});
 X.addEventListener('input',()=>{document.getElementById('incMl').href=document.getElementById('incMl').href.split('&body=')[0]+'&body='+encodeURIComponent(X.value);});
 document.getElementById('incCp').onclick=e=>{navigator.clipboard.writeText(X.value).then(()=>{e.target.textContent=S.inc_copied;setTimeout(()=>e.target.textContent=S.inc_copy,1500);});};
 document.getElementById('incCl').onclick=()=>dlg.close();}

// ISO 27001 by theme + regulations
function stackRows(themes){return themes.map(t=>{const tot=t.applicable||1;
 return `<div class="row"><div class="name">${esc(t.name)}</div><div class="stack">${D.stages.map(s=>t.counts[s]?`<span data-tip="${esc(t.name)} · ${esc(stLabel(s))}: ${t.counts[s]} / ${t.applicable}" style="width:${t.counts[s]/tot*100}%;background:${sw(s)}"></span>`:'').join('')}</div><div class="num">${fmt(t.pct)}%</div></div>`}).join('');}
function themeTable(themes){return `<details><summary>${esc(S.show_table)}</summary><table><thead><tr><th>${S.cols_theme[0]}</th>${D.stages.map(s=>`<th class="n">${esc(stLabel(s))}</th>`).join('')}<th class="n">${S.cols_theme[2]}</th></tr></thead><tbody>${themes.map(t=>`<tr><td>${esc(t.name)}</td>${D.stages.map(s=>`<td class="n">${t.counts[s]}</td>`).join('')}<td class="n">${fmt(t.pct)}%</td></tr>`).join('')}</tbody></table></details>`;}
const legend=`<div class="legend">${D.stages.map(s=>`<span><i style="background:${sw(s)}"></i>${esc(stLabel(s))}</span>`).join('')}</div>`;
if(D.themes.length||D.coverage.length){
 const left=D.themes.length?`<div class="card"><h2>${esc(S.iso_title)}</h2><p class="sub">${esc(S.iso_sub)}</p>${legend}${stackRows(D.themes)}${themeTable(D.themes)}</div>`:'';
 const right=D.coverage.length?`<div class="card" id="frameworks"><h2>${esc(S.fw_title)}</h2><p class="sub">${esc(S.fw_sub)}</p>${D.coverage.map(c=>`<div class="row" style="grid-template-columns:90px 1fr 56px"><div class="name">${esc(c.name)}</div>
 <div class="track" data-tip="${esc(c.name)}: ${fmt(c.pct)}% · ${esc(S.fw_counts.replace('{m}',c.met).replace('{p}',c.partial).replace('{g}',c.gap))}"><div class="fill" style="width:${c.pct}%"></div></div><div class="num">${fmt(c.pct)}%</div>
 <div class="cnt">${esc(S.fw_counts.replace('{m}',c.met).replace('{p}',c.partial).replace('{g}',c.gap))}${c.capped?` · <span class="capd">${esc(S.fw_capped.replace('{k}',c.capped))}</span>`:''}</div></div>`).join('')}<p class="sub" style="margin:10px 0 0">${esc(S.met_note)}</p></div>`:'';
 add('iso',`<div class="split">${left}${right}</div>`);
}
if(D.aims_themes.length) M.querySelector('#iso').insertAdjacentHTML('beforeend',`<div class="card" style="margin-top:12px"><h2>ISO 42001</h2>${legend}${stackRows(D.aims_themes)}${themeTable(D.aims_themes)}</div>`);

// AI Act
if(D.ai) add('ai',`<h2>${esc(S.ai_title)}</h2><p class="sub">${esc(S.ai_sub)}</p><div class="card" style="padding:0"><table><thead><tr>${S.cols_ai.map((c,i)=>`<th${i===5?' class="n"':''}>${esc(c)}</th>`).join('')}</tr></thead><tbody>${D.ai.map(a=>`<tr><td class="mono">${esc(a.id)}</td><td>${esc(a.name)}</td><td class="muted">${esc(S.role[a.role]||a.role)}</td><td><span class="pill cat">${ICON[a.category]}${esc(S.cat[a.category])}</span></td><td class="muted">${esc(a.why)}</td><td class="n mono">${esc(a.deadline)}</td></tr>`).join('')}</tbody></table></div>`);

// suppliers
if(D.suppliers) add('suppliers',`<h2>${esc(S.sup_title)}</h2><div class="card" style="padding:0"><table><thead><tr>${S.cols_sup.map((c,i)=>`<th${i>=2&&i<=5?' class="n"':''}>${esc(c)}</th>`).join('')}</tr></thead><tbody>${D.suppliers.map(x=>`<tr><td><b>${esc(x.name)}</b></td><td class="muted">${esc(x.service)}</td><td class="n">${x.tier}</td><td class="n">${x.risks}</td><td class="n">${x.high_risks}</td><td class="n">${x.residual_high}</td><td>${esc(x.owner)}</td></tr>`).join('')}</tbody></table></div>`);

// EBIOS RM: the four figures management asks for, then each risk before and after treatment
if(D.ebios){const E=D.ebios,bad=(g,v)=>(g===4&&v>=3)||(g>=3&&v===4),n=(a,b)=>E.risks.filter(r=>bad(r[a],r[b])).length,b=n('g','v');
 const T=[[E.retained,E.sources],[E.danger.length,0],[b,n('g2','v2')],[E.open,E.measures]];
 const lv=(g,v,l)=>`<span class="mono">G${g} V${v}</span> <span class="${bad(g,v)?'p1':'muted'}">${esc(l)}</span>`;
 add('ebios',`<h2>${esc(S.eb_title)}</h2><p class="sub">${esc(S.eb_sub.replace('{d}',E.date))}</p>
 <div class="tiles" style="--n:4">${T.map((t,i)=>`<div class="card tile"><div class="lbl">${esc(S.eb_t[i])}</div><div class="val ${i===2&&b?'p1':''}">${t[0]}</div><div class="hint">${esc(S.eb_h[i].replace('{n}',t[1]))}</div></div>`).join('')}</div>
 <div class="card" style="padding:0"><table><thead><tr>${S.eb_cols.map(c=>`<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${E.risks.map(r=>`<tr><td class="mono">${esc(r.id)}</td><td>${esc(r.name)}</td><td>${lv(r.g,r.v,r.lvl)}</td><td>${lv(r.g2,r.v2,r.lvl2)}</td><td class="muted">${esc(r.owner)}</td></tr>`).join('')}</tbody></table></div>`);}

// vulnerabilities: imported scans + threat watch
if(D.vuln){const V=D.vuln,SC=V.scan,W=V.watch;let h=`<h2>${esc(S.v_title)}</h2><p class="sub">${esc(S.v_sub)}</p>`;
 if(SC){const it=SC.items,x=it.filter(v=>v.exploited).length,wk=it.filter(v=>v.fix_within_days<=7).length;
  const T=[[S.v_expl,x,S.v_expl_h,x?'p1':''],[S.v_week,wk,S.v_week_h,''],...(SC.previous?[[S.v_fixed,SC.fixed.length,S.v_fixed_h.replace('{d}',SC.previous),'']]:[]),[S.v_open,it.length,S.v_open_h.replace('{h}',SC.hosts),'']];
  h+=`<div class="tiles" style="--n:${T.length}">${T.map(t=>`<div class="card tile"><div class="lbl">${esc(t[0])}</div><div class="val ${t[3]}">${t[1]}</div><div class="hint">${esc(t[2])}</div></div>`).join('')}</div>`;
  if(V.hist.length>1){const mx=Math.max(...V.hist.map(z=>z.open),1);
   h+=`<div class="card"><div class="lbl" style="font-size:12px;color:var(--ink-2);margin-bottom:8px">${esc(S.v_trend)}</div><div class="vbars">${V.hist.map(z=>`<div class="vb" data-tip="${esc(z.date)}: ${z.open} · ${esc(S.v_expl)} ${z.exploited}"><div class="vbt"><div class="vbf" style="height:${Math.round(z.open/mx*100)}%"><div class="vbx" style="height:${z.open?Math.round(z.exploited/z.open*100):0}%"></div></div></div><b>${z.open}</b><span class="mono muted">${esc(z.date)}</span></div>`).join('')}</div>
   <div class="muted" style="font-size:12px;margin-top:6px"><span class="sw sx"></span>${esc(S.v_expl)} <span class="sw"></span>${esc(S.v_open)}</div></div>`;}
  h+=`<div class="card" style="padding:0"><table><thead><tr>${S.v_cols.slice(0,SC.previous?5:4).map(c=>`<th>${esc(c)}</th>`).join('')}</tr></thead><tbody>${it.map(v=>{const why=[...(v.exploited?[`<b class="p1">${esc(S.v_why.x)}</b>`]:[]),...(v.ransomware?[esc(S.v_why.r)]:[]),esc(S.v_why[v.level]||v.level)+(v.cvss?` (CVSS ${esc(v.cvss)})`:'')].join(', ');
   return `<tr><td class="prio ${v.fix_within_days<=7?'p1':''}">${v.fix_within_days} ${esc(S.v_days)}</td><td><b>${esc(v.name)}</b>${v.cves.length?`<br><span class="mono muted">${esc(v.cves.slice(0,3).join(', '))}</span>`:''}</td><td class="mono muted">${esc(v.hosts.slice(0,3).join(', '))}${v.hosts.length>3?' +'+(v.hosts.length-3):''}</td><td>${why}</td>${SC.previous?`<td class="muted">${esc(S.v_tr[v.trend]||'')}</td>`:''}</tr>`}).join('')}</tbody></table></div>`;}
 if(W&&W.items.length){h+=`<div class="card"><h3 style="margin:0 0 4px">${esc(S.v_w_title)}</h3><p class="sub">${esc(S.v_w_sub.replace('{n}',W.days))}</p><ul class="due">${W.items.map(f=>`<li><span class="prio ${f.fix_within_days<=7?'p1':''}">${f.fix_within_days} ${esc(S.v_days)}</span><span><b>${esc(f.stack)}</b> ${esc(f.title)}<br><span class="muted">${[f.exploited?S.v_w_x:'',f.exposed?S.v_w_net:''].filter(Boolean).map(esc).join(' · ')}</span></span><a class="mono muted" href="${esc(f.link)}" target="_blank" rel="noopener">${esc(f.source)}</a></li>`).join('')}</ul>${W.total>W.items.length?`<p class="muted" style="font-size:12px">${esc(S.v_w_more.replace('{k}',W.total-W.items.length))}</p>`:''}</div>`;}
 add('vulns',h);}

// questionnaires
if(D.questionnaires) add('questionnaires',`<h2>${esc(S.q_title)}</h2><div class="card" style="padding:0"><table><thead><tr>${S.cols_q.map((c,i)=>`<th${i?' class="n"':''}>${esc(c)}</th>`).join('')}</tr></thead><tbody>${D.questionnaires.map(q=>`<tr><td class="mono">${esc(q.file)}</td><td class="n">${q.questions}</td><td class="n">${q.questions-q.to_check}</td><td class="n">${q.to_check}</td></tr>`).join('')}</tbody></table></div>`);

// actions
const fws=[...new Set(D.actions.map(a=>a.framework))];
add('actions',`<h2>${esc(S.act_title)}</h2><p class="sub">${esc(S.act_sub)}</p><div class="tools"><div class="seg" id="pseg">${['ALL','P1','P2','P3','P4'].map((p,i)=>`<button data-p="${p}" class="${i?'':'on'}">${p==='ALL'?esc(S.all):p}</button>`).join('')}</div>
<select id="afw"><option value="">${esc(S.framework)}${CL}${esc(S.all)}</option>${fws.map(f=>`<option>${esc(f)}</option>`).join('')}</select>
<input type="search" id="aq" placeholder="${esc(S.search)}"><span class="count" id="acount"></span></div>
<div class="card scroll" style="padding:0"><table><thead><tr>${S.cols_act.map((c,i)=>`<th${i===6?' class="n"':''}>${esc(c)}</th>`).join('')}</tr></thead><tbody id="abody"></tbody></table></div>`);
let aP='ALL';
function drawActions(){const f=document.getElementById('afw').value,q=document.getElementById('aq').value.toLowerCase();
 const rows=D.actions.filter(a=>(aP==='ALL'||a.priority===aP)&&(!f||a.framework===f)&&(!q||(a.id+' '+a.requirement+' '+a.owner).toLowerCase().includes(q)));
 document.getElementById('abody').innerHTML=rows.map(a=>`<tr><td><span class="prio ${a.priority==='P1'?'p1':''}">${a.priority}</span></td><td class="mono"><span class="ref">${esc(a.id)}</span><div class="muted" style="font-size:11px">${esc(a.framework)}</div></td><td>${esc(a.requirement)}</td><td><span class="pill"><span class="sw" style="background:${sw(a.status)}"></span>${esc(stLabel(a.status))}</span></td><td class="muted">${esc(a.action)}</td><td class="nowrap">${esc(a.owner||S.to_assign)}</td><td class="n mono">${esc(a.due)}${a.due<ref?`<div class="p1" style="font-size:11px;font-weight:600">${esc(S.late_days.replace('{d}',days(ref,a.due)))}</div>`:`<div class="muted" style="font-size:11px">${esc(S.in_days.replace('{d}',days(a.due,D.date)))}</div>`}</td></tr>`).join('');
 document.getElementById('acount').textContent=S.results.replace('{n}',rows.length);}
document.getElementById('pseg').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;aP=b.dataset.p;[...e.currentTarget.children].forEach(x=>x.classList.toggle('on',x===b));drawActions();});
document.getElementById('afw').onchange=drawActions;document.getElementById('aq').oninput=drawActions;drawActions();

// register
const rfw=[...new Set(D.register.map(r=>r.fw))];
add('register',`<h2>${esc(S.reg_title)}</h2><p class="sub">${esc(S.reg_sub)}</p><div class="tools"><select id="rfw"><option value="">${esc(S.framework)}${CL}${esc(S.all)}</option>${rfw.map(f=>`<option>${esc(f)}</option>`).join('')}</select>
<select id="rst"><option value="">${esc(S.status)}${CL}${esc(S.all)}</option>${[...D.stages,'n/a'].map(s=>`<option value="${s}">${esc(stLabel(s))}</option>`).join('')}</select>
<input type="search" id="rq" placeholder="${esc(S.search)}"><span class="count" id="rcount"></span></div>
<div class="card scroll" style="padding:0"><table><thead><tr>${S.cols_reg.map(c=>`<th>${esc(c)}</th>`).join('')}</tr></thead><tbody id="rbody"></tbody></table></div>`);
function drawRegister(){const f=document.getElementById('rfw').value,s=document.getElementById('rst').value,q=document.getElementById('rq').value.toLowerCase();
 const rows=D.register.filter(r=>(!f||r.fw===f)&&(!s||r.status===s)&&(!q||(r.id+' '+r.req+' '+r.evidence+' '+r.owner).toLowerCase().includes(q)));
 document.getElementById('rbody').innerHTML=rows.map(r=>`<tr><td class="muted" style="white-space:nowrap">${esc(r.fw)}</td><td class="mono"><span class="ref">${esc(r.id)}</span></td><td>${esc(r.req)}</td><td><span class="pill"><span class="sw" style="background:${sw(r.status)};${r.status==='n/a'?'border:1px solid var(--axis)':''}"></span>${esc(stLabel(r.status))}</span></td><td class="muted">${esc(r.evidence)||'<span style="opacity:.5">-</span>'}</td><td>${esc(r.owner)}</td></tr>`).join('');
 document.getElementById('rcount').textContent=S.results.replace('{n}',rows.length);}
['rfw','rst'].forEach(i=>document.getElementById(i).onchange=drawRegister);document.getElementById('rq').oninput=drawRegister;drawRegister();

M.insertAdjacentHTML('beforeend',`<footer>${esc(S.foot)}</footer>`);

// nav with scroll spy
const nav=document.getElementById('nav'), key={profile:'profile',steps:'steps',deadlines:'deadlines',glance:'glance',overview:'overview',iso:'iso',ai:'ai',suppliers:'suppliers',ebios:'ebios',vulns:'vulns',questionnaires:'questionnaires',actions:'actions',register:'register'};
nav.innerHTML=sections.map(id=>`<a href="#${id}" data-id="${id}">${esc(S.nav[key[id]])}</a>`).join('');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)nav.querySelectorAll('a').forEach(a=>a.classList.toggle('on',a.dataset.id===e.target.id));}),{rootMargin:'-30% 0px -60% 0px'});
sections.forEach(id=>io.observe(document.getElementById(id)));

// motion: charts draw in once their section scrolls into view; numbers count up. Off for reduced motion and print.
const root0=document.documentElement;
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const showAll=()=>sections.forEach(id=>document.getElementById(id).classList.add('in'));
if(!calm&&'IntersectionObserver' in window){
 document.documentElement.classList.add('anim');
 const rv=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rv.unobserve(e.target);}}),{threshold:.12});
 sections.forEach(id=>rv.observe(document.getElementById(id)));
 addEventListener('beforeprint',showAll);
 document.querySelectorAll('.tile .val').forEach(v=>{const n=v.firstChild;if(!n||n.nodeType!==3)return;const raw=n.textContent.trim(),num=parseFloat(raw.replace(',','.'));
  if(isNaN(num)||!num)return;const dec=(raw.split(/[.,]/)[1]||'').length,t0=performance.now(),dur=900;
  const step=t=>{const k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3),x=(num*e).toFixed(dec);n.textContent=D.lang==='fr'?x.replace('.',','):x;if(k<1)requestAnimationFrame(step);};
  requestAnimationFrame(step);});
}else showAll();

// open at a section when the link has one (#deadlines), once the page is built
// presentation mode: #only=glance shows a single section (for slides, sharing one chart, or screenshots)
const only=decodeURIComponent(location.hash).match(/^#only=([\w-]+)/);
if(only&&document.getElementById(only[1])){sections.forEach(id=>{const e=document.getElementById(id);if(id!==only[1])e.style.display='none';else e.classList.add('in');});
 const f=M.querySelector('footer');if(f)f.style.display='none';}
else if(location.hash){const t=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(t){t.classList.add('in');root0.style.scrollBehavior='auto';t.scrollIntoView();root0.style.scrollBehavior='';}}

// tooltip
const tip=document.getElementById('tip');
document.addEventListener('mousemove',e=>{const t=e.target.closest('[data-tip]');if(!t){tip.style.opacity=0;return;}
 tip.textContent=t.dataset.tip;tip.style.opacity=1;const x=Math.min(e.clientX+14,innerWidth-tip.offsetWidth-8);tip.style.left=x+'px';tip.style.top=(e.clientY+16)+'px';});

// theme and print
const root=document.documentElement, tb=document.getElementById('theme');
function setTheme(t){if(t)root.dataset.theme=t;else delete root.dataset.theme;tb.textContent=S.theme_btn+CL+(t||'auto');try{localStorage.setItem('grc-theme',t||'')}catch(e){}}
let saved='';try{saved=localStorage.getItem('grc-theme')||''}catch(e){} setTheme(saved);
tb.onclick=()=>{const order=['','light','dark'];setTheme(order[(order.indexOf(root.dataset.theme||'')+1)%3]);};
const pb=document.getElementById('print');pb.textContent=S.print;pb.onclick=()=>print();
})();
</script>
</body>
</html>
"""
