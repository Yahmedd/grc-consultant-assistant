"""EBIOS Risk Manager pack: the five workshops of the French risk analysis method, drafted from the client's files.

Usage: assistant.py ebios <client> [date] [--fr]
Reads the shared client files (profile.json, assets.csv, bia.csv, register.csv, suppliers, tech_stack.csv,
the ISMS risk register, the latest scan and threat watch) and writes output/ebios/ (EBIOS-01 to EBIOS-05
and ebios_workbook.xlsx). Its own client file is ebios_sources.csv (risk sources and target objectives),
drafted on the first run. Drafted values are marked "[TO CONFIRM in workshop]" until the client confirms them.
The method's steps follow ANSSI's EBIOS RM; every sentence here is my own wording.
"""
import json
import re
from datetime import date

from .. import docmeta, gap
from ..continuity import bia
from ..continuity.plans import _tbl
from . import data as D
from . import workshops as W


def _isms_impacts(ws, d):
    """Highest impact per ISMS risk ID (R01...), from the same build as the ISMS risk register."""
    from .. import isms
    try:
        _docs, sheets, _n, _h = isms.build(ws, d, "en")
        rows = next(s[2] for s in sheets if s[0] == "Risks")
    except Exception:  # no register yet: fall back to the template impacts
        return {r[0]: r[6] for r in isms.RISKS}
    out = {}
    for r in rows:
        k = str(r[0]).split("-")[0]
        out[k] = max(out.get(k, 0), int(r[4]))
    return out


def _grid(risks, gk, vk, fr):
    t = lambda en, f_: f_ if fr else en
    head = [t("Severity \\ Likelihood", "Gravité \\ Vraisemblance")] + [f"V{v}" for v in range(1, 5)]
    rows = []
    for g in range(4, 0, -1):
        rows.append([f"G{g}"] + [", ".join(r["id"] for r in risks if r[gk] == g and r[vk] == v) or " " for v in range(1, 5)])
    return _tbl(head, rows)


def run(ws, day=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    t = lambda en, f_: f_ if fr else en
    if not (ws.dir / "profile.json").exists():
        return "Run the intake first: assistant.py intake " + ws.slug
    d = date.fromisoformat(day) if day else date.today()
    prof = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8"))
    ans = prof["answers"]
    keys = {a["key"] for a in prof["applies"]}
    lead = docmeta.lead(ans, fr)
    mark = D.TO_CONFIRM[fr]
    ok = t("confirmed", "confirmé")
    sec = W.sector(prof)

    from .. import isms, vulnscan, watch
    from ..intake import tr
    leads = ("Security Officer", "Responsable sécurité") if ans.get("security_lead") == "yes" else ("CEO (acting security lead)", "Dirigeant (sécurité par intérim)")
    assets, _ = isms._assets(ws, ans, leads, fr)
    if fr:  # "(Paris region)" from the hosting answer -> "(région Paris)"
        for a in assets:
            a["name"] = re.sub(r"\((\w+) region\)", lambda m: f"(région {D.COUNTRY_FR.get(m.group(1), m.group(1))})", a["name"])
    bia.draft(ws, prof, docmeta.lead(ans, False))
    acts, _sysl, _gaps = bia.load(ws, fr)
    titles = isms._titles(fr)

    # ---- workshop 1
    vals = W.values(ws, sec, acts, assets, fr)
    fev = W.feared(sec, vals, _isms_impacts(ws, d), fr)
    base = W.baseline(ws, fr)
    status = base["status"] if base else {}
    # ---- workshop 2
    pairs, drafted = W.sources(ws, sec, fr)
    # ---- workshop 3
    parties = W.ecosystem(ws, sec, prof, fr)
    strat = W.strategic(sec, pairs, fev, parties, vals, fr)
    # ---- workshop 4
    scan, wat = vulnscan.latest(ws, d), watch.latest(ws, d)
    ops, on_hosts, alerts = W.operational(sec, strat, scan, wat, fr)
    # ---- workshop 5
    risks, plan = W.treatment(ops, status, lead, d, titles, fr)

    fin = "dora" in keys
    intro = [t("EBIOS Risk Manager is the risk analysis method published by ANSSI, the French national cybersecurity agency. It works in five workshops: "
               "what we must protect and how well it is protected today (1), who would attack and why (2), which paths through partners and suppliers they would take (3), "
               "how the attack would unfold step by step (4), and what we decide to do about each risk (5). Its result serves as the ISO 27001 risk assessment (clauses 6.1.2 and 8.2).",
               "EBIOS Risk Manager est la méthode d'analyse de risque publiée par l'ANSSI. Elle se déroule en cinq ateliers : ce qu'il faut protéger et son niveau de protection actuel (1), "
               "qui attaquerait et pourquoi (2), par quels partenaires et fournisseurs passerait l'attaque (3), comment elle se déroulerait étape par étape (4), "
               "et ce que l'on décide pour chaque risque (5). Le résultat tient lieu d'appréciation des risques ISO 27001 (exigences 6.1.2 et 8.2)."), "",
             t(f"This is a draft built from the client's files. Every value marked {mark} is a proposal to discuss with the people concerned; "
               "the analysis becomes final once the workshops have confirmed it and management has signed the residual risks.",
               f"Ceci est un projet construit à partir des fichiers du client. Chaque valeur marquée {mark} est une proposition à discuter avec les personnes concernées ; "
               "l'analyse n'est définitive qu'une fois confirmée en atelier et les risques résiduels signés par la direction."), ""]
    st = lambda c: ok if c else mark

    # ---------------- EBIOS-01
    w1 = intro + ["## " + t("Missions", "Missions"), ""] + [f"- {f_ if fr else en}" for en, f_ in D.MISSIONS[sec]] + [""]
    w1 += ["## " + t("Business values and supporting assets", "Valeurs métier et biens supports"), "",
           t("The business values are the activities from the BIA and the information the company lives on. The supporting assets come from assets.csv.",
             "Les valeurs métier sont les activités de la BIA et les informations dont vit l'entreprise. Les biens supports viennent de assets.csv."), ""]
    w1 += _tbl(["ID", t("Kind", "Nature"), t("Business value", "Valeur métier"), t("Owner", "Responsable"), t("Supporting assets", "Biens supports"), t("Status", "Statut")],
               [[v["id"], v["kind"], v["name"], v["owner"] or lead, "; ".join(v["assets"]) or "-", st(v["confirmed"])] for v in vals])
    w1 += ["", "## " + t("Feared events", "Événements redoutés"), "",
           t("Severity starts from the sector template, then takes the highest of the BIA impact for that activity and the impact of the matching risk in the ISMS register.",
             "La gravité part du modèle sectoriel, puis prend la plus haute valeur entre l'impact BIA de l'activité et l'impact du risque correspondant dans le registre du SMSI."), ""]
    w1 += _tbl(["ID", t("Business value", "Valeur métier"), t("Criterion", "Critère"), t("Feared event", "Événement redouté"), t("Impacts", "Impacts"),
                t("Severity", "Gravité"), t("Based on", "Fondée sur"), t("Status", "Statut")],
               [[f["id"], f["value"], f["crit"], f["name"], f["impacts"], f"G{f['sev']}", f["why"], st(f["confirmed"])] for f in fev])
    w1 += ["", "### " + t("Severity scale", "Échelle de gravité"), ""] + _tbl([t("Level", "Niveau"), t("Meaning", "Signification")],
                                                                          [[f"G{n}", f_ if fr else en] for n, en, f_ in D.SEVERITY])
    w1 += ["", "## " + t("Security baseline", "Socle de sécurité"), "",
           t("Rules the company must already meet: ", "Référentiels que l'entreprise doit déjà respecter : ") + ", ".join(tr(a["name"], lang) for a in prof["applies"]) + ".", ""]
    if base:
        w1 += [t("Status of ISO 27001 from the register (gap analysis and evidence). Score: proven 100%, in place 75%, written 50%, under way 25%.",
                 "État ISO 27001 d'après le registre (analyse d'écarts et preuves). Note : prouvé 100 %, en place 75 %, rédigé 50 %, en cours 25 %."), ""]
        w1 += _tbl([t("Theme", "Thème"), t("Applicable", "Applicables"), t("Proven", "Prouvées"), t("In place or written", "En place ou rédigées"),
                    t("Under way", "En cours"), t("Not started", "Non commencées"), "%"], base["themes"])
        w1 += ["", "### " + t("Gaps in the baseline", "Écarts au socle"), ""]
        w1 += _tbl(["ID", t("Requirement", "Exigence"), t("Status", "Statut")], base["gaps"][:20]) if base["gaps"] else \
            [t("No requirement left not started or under way.", "Aucune exigence non commencée ou en cours.")]
        if len(base["gaps"]) > 20:
            w1 += ["", t(f"…and {len(base['gaps']) - 20} more in the workbook.", f"…et {len(base['gaps']) - 20} autres dans le classeur.")]
    else:
        w1 += [t(f"No register yet: run assistant.py gap {ws.slug} first.", f"Pas encore de registre : lancer d'abord assistant.py gap {ws.slug}.")]

    # ---------------- EBIOS-02
    w2 = [t("Who could want to harm the company, and what they would be after. Each pair is scored 1 to 4 on motivation, resources and how active such attackers are "
            "against this sector. A pair scoring 8 or more out of 12 is retained for the next workshops; the client can override that in the Retained column.",
            "Qui pourrait vouloir nuire à l'entreprise, et ce qu'il chercherait. Chaque couple est noté de 1 à 4 sur la motivation, les ressources et l'activité de ce type "
            "d'attaquant contre le secteur. Un couple qui obtient 8 sur 12 ou plus est retenu pour la suite ; le client peut changer ce choix dans la colonne Retenu."), ""]
    if drafted:
        w2 += [t(f"First draft written to workspaces/{ws.slug}/ebios_sources.csv from the sector.",
                 f"Premier projet écrit dans workspaces/{ws.slug}/ebios_sources.csv à partir du secteur."), ""]
    yn = lambda b: t("yes", "oui") if b else t("no", "non")
    w2 += _tbl(["ID", t("Risk source", "Source de risque"), t("Target objective", "Objectif visé"), t("Motivation", "Motivation"), t("Resources", "Ressources"),
                t("Activity", "Activité"), t("Relevance", "Pertinence"), t("Retained", "Retenu"), t("Status", "Statut")],
               [[p["id"], p["source"], p["objective"], p["m"], p["r"], p["a"], f"{p['total']}/12 {p['level']}", yn(p["retained"]) + (" *" if p["forced"] else ""),
                 st(p["confirmed"])] for p in pairs])
    if any(p["forced"] for p in pairs):
        w2 += ["", t("\\* chosen by the client, not by the score.", "\\* choix du client, pas de la note.")]
    w2 += ["", "## " + t("Retained pairs", "Couples retenus"), ""] + [f"- **{p['id']}** {p['source']}: {p['objective']}" if not fr else
                                                                       f"- **{p['id']}** {p['source']} : {p['objective']}" for p in pairs if p["retained"]]

    # ---------------- EBIOS-03
    w3 = [t("The attacker rarely comes in through the front door: suppliers, partners and tools are often easier. Each stakeholder is scored 1 to 4: "
            "how much the company depends on it, how far it reaches into the systems, how mature its security is, and how much it can be trusted. "
            "Threat level = (dependency × penetration) ÷ (maturity × trust). From 2: danger zone; from 1: under control; below 1: watch.",
            "L'attaquant passe rarement par la porte d'entrée : fournisseurs, partenaires et outils sont souvent plus faciles. Chaque partie prenante est notée de 1 à 4 : "
            "dépendance de l'entreprise envers elle, pénétration dans les systèmes, maturité de sa sécurité et confiance qu'on peut lui accorder. "
            "Niveau de menace = (dépendance × pénétration) ÷ (maturité × confiance). À partir de 2 : zone de danger ; de 1 : zone de contrôle ; sous 1 : veille."), "",
          "## " + t("Ecosystem map", "Cartographie de l'écosystème"), ""]
    w3 += _tbl([t("Stakeholder", "Partie prenante"), t("Category", "Catégorie"), t("Dependency", "Dépendance"), t("Penetration", "Pénétration"),
                t("Maturity", "Maturité"), t("Trust", "Confiance"), t("Threat", "Menace"), t("Zone", "Zone"), t("Status", "Statut")],
               [[("⚠ **" + p["name"] + "**") if p["zone"] == "danger" else p["name"], p["catname"], p["dep"], p["pen"], p["mat"], p["trust"],
                 f"{p['threat']:g}", W.ZONE[p["zone"]][fr], mark] for p in parties])
    danger = [p for p in parties if p["zone"] == "danger"]
    w3 += ["", t(f"Most dangerous: {', '.join(p['name'] for p in danger) or 'none'}.", f"Les plus dangereuses : {', '.join(p['name'] for p in danger) or 'aucune'}."), "",
           "## " + t("Strategic scenarios", "Scénarios stratégiques"), ""]
    w3 += _tbl(["ID", t("Risk source and objective", "Source de risque et objectif"), t("Scenario", "Scénario"), t("Through", "En passant par"),
                t("Feared events", "Événements redoutés"), t("Severity", "Gravité"), t("Status", "Statut")],
               [[s["id"], f"{s['pair']['id']} {s['pair']['source']}", s["name"],
                 ", ".join(s["via"] + ([t("direct attack", "attaque directe")] if s["direct"] else [])) or t("direct attack", "attaque directe"),
                 ", ".join(f["id"] for f in s["feared"]), f"G{s['sev']}", st(s["confirmed"])] for s in strat])
    w3 += ["", "## " + t("Ecosystem security measures", "Mesures de sécurité de l'écosystème"), "",
           t("For each stakeholder in the danger zone, measures that lower its threat level (raise maturity or trust, or reduce penetration).",
             "Pour chaque partie prenante en zone de danger, des mesures qui abaissent son niveau de menace (relever maturité ou confiance, ou réduire la pénétration)."), ""]
    eco = [[p["name"], "; ".join(D.MEASURES[m][1] if fr else D.MEASURES[m][0] for m in W.ECO_MEASURES[p["cat"]]),
            ", ".join(c for m in W.ECO_MEASURES[p["cat"]] for c in D.MEASURES[m][2])] for p in danger]
    w3 += _tbl([t("Stakeholder", "Partie prenante"), t("Measure", "Mesure"), t("ISO 27001 Annex A", "ISO 27001 annexe A")], eco) if eco else \
        [t("No stakeholder in the danger zone.", "Aucune partie prenante en zone de danger.")]

    # ---------------- EBIOS-04
    w4 = [t("How each strategic scenario would play out technically, in four phases: learn about the target, get in, find what matters, act on it. "
            "Each step is mapped to MITRE ATT&CK techniques (attack.mitre.org), so the security team can check its detection against them.",
            "Comment chaque scénario stratégique se déroulerait techniquement, en quatre phases : se renseigner sur la cible, entrer, trouver ce qui compte, agir. "
            "Chaque étape est rattachée aux techniques MITRE ATT&CK (attack.mitre.org), pour que l'équipe sécurité vérifie sa détection face à elles."), ""]
    if on_hosts:
        w4 += [t(f"Vulnerability scan of {scan['date']}: {len(on_hosts)} flaw(s) that attackers use now are open on the client's own hosts. "
                 "The likelihood of the scenarios that start with a known flaw is raised by two levels, as in the ISMS risk register.",
                 f"Scan de vulnérabilités du {scan['date']} : {len(on_hosts)} faille(s) exploitée(s) en ce moment sont ouvertes sur les hôtes du client. "
                 "La vraisemblance des scénarios qui démarrent par une faille connue est relevée de deux niveaux, comme dans le registre des risques du SMSI."), ""]
    elif alerts:
        w4 += [t(f"Threat watch of {wat['date']}: {len(alerts)} flaw(s) actively exploited in products the client uses. "
                 "The likelihood of the scenarios that start with a known flaw is raised by one level.",
                 f"Veille menaces du {wat['date']} : {len(alerts)} faille(s) activement exploitée(s) dans des produits utilisés par le client. "
                 "La vraisemblance des scénarios qui démarrent par une faille connue est relevée d'un niveau."), ""]
    w4 += ["## " + t("Likelihood scale", "Échelle de vraisemblance"), ""] + _tbl([t("Level", "Niveau"), t("Meaning", "Signification")],
                                                                                 [[f"V{n}", f_ if fr else en] for n, en, f_ in D.LIKELIHOOD])
    w4 += ["", "## " + t("Summary", "Synthèse"), ""]
    w4 += _tbl(["ID", t("Strategic scenario", "Scénario stratégique"), t("Template", "Modèle"), t("Likelihood", "Vraisemblance"), t("Raised because", "Relevée car"),
                t("ISMS risks", "Risques SMSI"), t("Status", "Statut")],
               [[o["id"], f"{o['ss']['id']} {o['ss']['name']}", f"V{o['base']}", f"V{o['v']}", o["why"] or "-", ", ".join(o["isms"]), st(o["confirmed"])] for o in ops])
    for o in ops:
        w4 += ["", f"## {o['id']}: {o['ss']['name']}" if not fr else f"## {o['id']} : {o['ss']['name']}", ""]
        w4 += _tbl(["#", t("Phase", "Phase"), t("Attacker action", "Action de l'attaquant"), "ATT&CK"],
                   [[i, ph, txt, ", ".join(tech)] for i, (ph, txt, tech) in enumerate(o["steps"], 1)])

    # ---------------- EBIOS-05
    w5 = [t("Each operational scenario becomes a risk, placed by severity (G) and likelihood (V). Rule used here: "
            "unacceptable when severity 4 meets likelihood 3 or more, or severity 3 or more meets likelihood 4; to reduce when severity × likelihood is 6 or more; "
            "otherwise acceptable. Management confirms this rule with the risk appetite.",
            "Chaque scénario opérationnel devient un risque, placé selon sa gravité (G) et sa vraisemblance (V). Règle retenue ici : "
            "inacceptable quand une gravité 4 rencontre une vraisemblance 3 ou plus, ou une gravité 3 ou plus une vraisemblance 4 ; à réduire quand gravité × vraisemblance "
            "vaut 6 ou plus ; acceptable sinon. La direction confirme cette règle avec l'appétence au risque."), "",
          t(f"Levels before and after treatment, due dates and owners: {mark}.", f"Niveaux avant et après traitement, échéances et responsables : {mark}."), "",
          "## " + t("Risk map before treatment", "Cartographie des risques avant traitement"), ""]
    w5 += _grid(risks, "g", "v", fr)
    w5 += ["", "## " + t("Risk map after treatment", "Cartographie des risques après traitement"), ""] + _grid(risks, "g2", "v2", fr)
    w5 += ["", "## " + t("Risks", "Risques"), ""]
    w5 += _tbl(["ID", t("Scenario", "Scénario"), t("Before", "Avant"), t("Measures to add", "Mesures à ajouter"), t("After", "Après"), t("ISMS risks", "Risques SMSI")],
               [[r["id"], r["name"], f"G{r['g']} V{r['v']} {r['lvl']}", ", ".join(m["id"] for m in plan if m["key"] in r["todo"]) or "-",
                 f"G{r['g2']} V{r['v2']} {r['lvl2']}", ", ".join(r["isms"])] for r in risks])
    w5 += ["", "## " + t("Treatment plan", "Plan de traitement"), "",
           t("Measures already proven in the register are kept as they are; the others get a due date (90 days when they treat several risks, 180 otherwise). "
             "Patching follows the deadline of the scan or threat watch when attackers already use an open flaw.",
             "Les mesures déjà prouvées dans le registre sont maintenues ; les autres reçoivent une échéance (90 jours si elles traitent plusieurs risques, 180 sinon). "
             "La correction des failles suit le délai du scan ou de la veille quand des attaquants exploitent déjà une faille ouverte."), ""]
    w5 += _tbl(["ID", t("Measure", "Mesure"), t("ISO 27001 Annex A", "ISO 27001 annexe A"), t("Treats", "Traite"), t("Status", "Statut"),
                t("Due", "Échéance"), t("Owner", "Responsable")],
               [[m["id"], m["name"], m["ctl_txt"], ", ".join(m["risks"]), m["status"], m["due"], m["owner"]] for m in plan])
    w5 += ["", "## " + t("Residual risks", "Risques résiduels"), "",
           t("What remains once the plan is done. Each residual risk has an owner who accepts it in writing, or asks for more measures.",
             "Ce qui reste une fois le plan réalisé. Chaque risque résiduel a un propriétaire qui l'accepte par écrit ou demande des mesures supplémentaires."), ""]
    w5 += _tbl(["ID", t("Residual risk", "Risque résiduel"), t("Level", "Niveau"), t("Owner", "Propriétaire"), t("Accepted by (name, date)", "Accepté par (nom, date)")],
               [[r["id"], r["name"], f"G{r['g2']} V{r['v2']} {r['lvl2']} {mark}", r["owner"], ""] for r in risks])
    w5 += ["", t("The same risks appear in the ISMS risk register (column ISMS risks). Keep both in step: the register is the day-to-day list, this analysis explains why.",
                 "Les mêmes risques figurent dans le registre des risques du SMSI (colonne Risques SMSI). Garder les deux alignés : le registre sert au suivi courant, cette analyse en donne les raisons.")]

    ws_n = lambda n: t(f"EBIOS RM workshop {n}", f"Atelier {n} EBIOS RM")
    docs = {
        "01_scope_baseline": (t("Scope and security baseline", "Cadrage et socle de sécurité"), ws_n(1) + ", ISO 27001 4.3, 6.1.2" + (", PCI DSS" if "pci" in keys else ""), w1),
        "02_risk_sources": (t("Risk sources and target objectives", "Sources de risque et objectifs visés"), ws_n(2) + ", ISO 27001 6.1.2 c", w2),
        "03_strategic_scenarios": (t("Strategic scenarios and ecosystem", "Scénarios stratégiques et écosystème"),
                                   ws_n(3) + ", ISO 27001 A.5.19-A.5.22" + (", DORA Art. 28" if fin else ""), w3),
        "04_operational_scenarios": (t("Operational scenarios", "Scénarios opérationnels"), ws_n(4) + ", ISO 27001 6.1.2 d, A.5.7", w4),
        "05_risk_treatment": (t("Risk treatment", "Traitement du risque"), ws_n(5) + ", ISO 27001 6.1.3, 8.3", w5),
    }
    out = ws.output / "ebios"
    out.mkdir(parents=True, exist_ok=True)
    sfx = gap._sfx(lang)
    for i, (key, (ttl, covers, body)) in enumerate(docs.items(), 1):
        head = docmeta.header(f"EBIOS RM: {ttl}" if not fr else f"EBIOS RM : {ttl}", ws.name, f"EBIOS-{i:02d}", d.isoformat(), lead, covers, fr, ws.fictional)
        (out / f"{key}{sfx}.md").write_text("\n".join(head + body + docmeta.history(d.isoformat(), lead, fr)) + "\n", encoding="utf-8")

    stp = lambda c: ok if c else mark
    sheets = [
        (t("Business values", "Valeurs métier"), ["ID", t("Kind", "Nature"), t("Business value", "Valeur métier"), t("Owner", "Responsable"),
                                                  t("Supporting assets", "Biens supports"), t("Status", "Statut")],
         [[v["id"], v["kind"], v["name"], v["owner"] or lead, "; ".join(v["assets"]), stp(v["confirmed"])] for v in vals], None),
        (t("Feared events", "Événements redoutés"), ["ID", t("Business value", "Valeur métier"), t("Criterion", "Critère"), t("Feared event", "Événement redouté"),
                                                     t("Impacts", "Impacts"), t("Severity (1-4)", "Gravité (1-4)"), t("Based on", "Fondée sur"), t("Status", "Statut")],
         [[f["id"], f["value"], f["crit"], f["name"], f["impacts"], f["sev"], f["why"], stp(f["confirmed"])] for f in fev], None),
        (t("Baseline", "Socle"), ["ID", t("Requirement", "Exigence"), t("Status", "Statut")], base["gaps"] if base else [], None),
        (t("Risk sources", "Sources de risque"), ["ID", t("Risk source", "Source de risque"), t("Target objective", "Objectif visé"), t("Motivation", "Motivation"),
                                                  t("Resources", "Ressources"), t("Activity", "Activité"), t("Relevance (/12)", "Pertinence (/12)"), t("Retained", "Retenu"),
                                                  t("Status", "Statut")],
         [[p["id"], p["source"], p["objective"], p["m"], p["r"], p["a"], p["total"], yn(p["retained"]), stp(p["confirmed"])] for p in pairs],
         (7, [t("yes", "oui"), t("no", "non")])),
        (t("Ecosystem", "Écosystème"), [t("Stakeholder", "Partie prenante"), t("Category", "Catégorie"), t("Dependency", "Dépendance"), t("Penetration", "Pénétration"),
                                        t("Maturity", "Maturité"), t("Trust", "Confiance"), t("Threat", "Menace"), t("Zone", "Zone"), t("Status", "Statut")],
         [[p["name"], p["catname"], p["dep"], p["pen"], p["mat"], p["trust"], p["threat"], W.ZONE[p["zone"]][fr], mark] for p in parties], None),
        (t("Strategic scenarios", "Scénarios stratégiques"), ["ID", t("Pair", "Couple"), t("Scenario", "Scénario"), t("Through", "En passant par"),
                                                              t("Feared events", "Événements redoutés"), t("Severity", "Gravité"), t("Status", "Statut")],
         [[s["id"], s["pair"]["id"], s["name"], ", ".join(s["via"]), ", ".join(f["id"] for f in s["feared"]), s["sev"], stp(s["confirmed"])] for s in strat], None),
        (t("Operational scenarios", "Scénarios opérationnels"), ["ID", "#", t("Phase", "Phase"), t("Attacker action", "Action de l'attaquant"), "ATT&CK",
                                                                 t("Likelihood", "Vraisemblance"), t("Status", "Statut")],
         [[o["id"], i, ph, txt, ", ".join(tech), o["v"], stp(o["confirmed"])] for o in ops for i, (ph, txt, tech) in enumerate(o["steps"], 1)], None),
        (t("Risks", "Risques"), ["ID", t("Scenario", "Scénario"), "G", "V", t("Level", "Niveau"), t("Residual G", "G résiduelle"), t("Residual V", "V résiduelle"),
                                 t("Residual level", "Niveau résiduel"), t("Owner", "Propriétaire"), t("ISMS risks", "Risques SMSI"), t("Status", "Statut"),
                                 t("Accepted by (name, date)", "Accepté par (nom, date)")],
         [[r["id"], r["name"], r["g"], r["v"], r["lvl"], r["g2"], r["v2"], r["lvl2"], r["owner"], ", ".join(r["isms"]), mark, ""] for r in risks], None),
        (t("Treatment plan", "Plan de traitement"), ["ID", t("Measure", "Mesure"), t("ISO 27001 Annex A", "ISO 27001 annexe A"), t("Treats", "Traite"),
                                                     t("Status", "Statut"), t("Due", "Échéance"), t("Owner", "Responsable")],
         [[m["id"], m["name"], ", ".join(m["controls"]), ", ".join(m["risks"]), m["status"], m["due"], m["owner"]] for m in plan], None),
    ]
    isms._xlsx(out / f"ebios_workbook{sfx}.xlsx", sheets)
    # summary read by the dashboard
    (ws.dir / "checks").mkdir(exist_ok=True)
    (ws.dir / "checks" / f"ebios_summary{sfx}.json").write_text(json.dumps({
        "date": d.isoformat(), "sources": len(pairs), "retained": sum(p["retained"] for p in pairs), "danger": [p["name"] for p in danger],
        "risks": [{k: r[k] for k in ("id", "name", "g", "v", "lvl", "g2", "v2", "lvl2", "owner")} for r in risks],
        "measures": len(plan), "open": sum(m["due"] != "-" for m in plan)}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    bad = sum(r["lvl"] == t("Unacceptable", "Inacceptable") for r in risks)
    bad2 = sum(r["lvl2"] == t("Unacceptable", "Inacceptable") for r in risks)
    return (f"{ws.label}: " + t(f"EBIOS RM: {len(fev)} feared events, {sum(p['retained'] for p in pairs)}/{len(pairs)} risk sources retained, "
                                f"{len(danger)} dangerous stakeholder(s), {len(risks)} risks ({bad} unacceptable before treatment, {bad2} after), "
                                f"{len(plan)} measures. Written: output/ebios/",
                                f"EBIOS RM : {len(fev)} événements redoutés, {sum(p['retained'] for p in pairs)}/{len(pairs)} sources de risque retenues, "
                                f"{len(danger)} partie(s) prenante(s) dangereuse(s), {len(risks)} risques ({bad} inacceptable(s) avant traitement, {bad2} après), "
                                f"{len(plan)} mesures. Écrit : output/ebios/"))
