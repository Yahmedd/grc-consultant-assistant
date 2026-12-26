"""AI Act screening and ISO/IEC 42001 gap check for one client workspace (English or French).

Steps:
  1. `ai <slug> init` writes ai_systems.csv (inventory, one row per AI system),
     aims_gap.csv (ISO 42001 clauses 4-10 and 38 Annex A controls) and an interview sheet;
  2. the consultant fills the inventory (yes/no answers) and one status per ISO 42001 line;
  3. `ai <slug>` classifies each system under the EU AI Act, lists its obligations and
     deadlines, scores ISO 42001, links each obligation to the ISO 42001 work that proves it,
     and shows what the client's ISO 27001 work (gap.csv) already covers.

AI Act dates are those of Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744
(Digital Omnibus, in force 27 July 2026). This is a first screening to confirm with legal
counsel, not legal advice.
"""
import csv
from collections import Counter
from datetime import date, timedelta

from . import gap
from .workspace import KNOWLEDGE
from . import safecells

INVENTORY = ["id", "name", "description", "role", "prohibited_practice", "annex_i_product", "annex_iii_area",
             "art6_3_exception", "profiles_people", "interacts_with_people", "generates_synthetic_content",
             "emotion_or_biometric_categorisation", "deepfake", "gpai_model_provider", "owner", "notes"]

ANNEX_III = {"1": ("biometrics", "biométrie"), "2": ("critical infrastructure", "infrastructures critiques"),
             "3": ("education and training", "éducation et formation"),
             "4": ("employment and management of workers", "emploi et gestion des travailleurs"),
             "5": ("access to essential services (credit, insurance, public benefits)",
                   "accès aux services essentiels (crédit, assurance, prestations publiques)"),
             "6": ("law enforcement", "répression"), "7": ("migration and border control", "migration et contrôle aux frontières"),
             "8": ("justice and democratic processes", "justice et processus démocratiques")}

DATES = {"prohibited": date(2025, 2, 2), "literacy": date(2025, 2, 2), "gpai": date(2025, 8, 2),
         "transparency": date(2026, 8, 2), "annex_iii": date(2027, 12, 2), "annex_i": date(2028, 8, 2)}

# obligation key -> (AI Act article, English, French)
OBL = {
    "stop": ("Art. 5", "Stop or redesign the system: this practice is banned", "Arrêter ou modifier le système : cette pratique est interdite"),
    "literacy": ("Art. 4", "Make sure staff who build or use AI have enough AI literacy", "Assurer une culture IA suffisante aux personnes qui développent ou utilisent l'IA"),
    "risk": ("Art. 9", "Risk management system for the whole life cycle", "Système de gestion des risques sur tout le cycle de vie"),
    "data": ("Art. 10", "Data governance: quality, relevance and bias checks of training data", "Gouvernance des données : qualité, pertinence et biais des données d'entraînement"),
    "techdoc": ("Art. 11", "Technical documentation before release", "Documentation technique avant la mise sur le marché"),
    "logs": ("Art. 12", "Automatic event logs", "Journaux d'événements automatiques"),
    "instructions": ("Art. 13", "Clear instructions for use for deployers", "Notice d'utilisation claire pour les utilisateurs"),
    "oversight": ("Art. 14", "Human oversight built in", "Contrôle humain intégré"),
    "robust": ("Art. 15", "Accuracy, robustness and cybersecurity", "Exactitude, robustesse et cybersécurité"),
    "qms": ("Art. 17", "Quality management system", "Système de management de la qualité"),
    "conformity": ("Art. 43", "Conformity assessment, CE marking and EU declaration of conformity", "Évaluation de la conformité, marquage CE et déclaration UE de conformité"),
    "register": ("Art. 49", "Registration in the EU database", "Enregistrement dans la base de données de l'UE"),
    "pmm": ("Art. 72", "Post-market monitoring", "Surveillance après commercialisation"),
    "incident": ("Art. 73", "Report serious incidents to the authority", "Signalement des incidents graves à l'autorité"),
    "deployer": ("Art. 26", "Use as instructed, assign trained people for oversight, check input data, keep logs at least 6 months, inform affected workers", "Utiliser selon la notice, confier le contrôle humain à des personnes formées, vérifier les données d'entrée, garder les journaux au moins 6 mois, informer les travailleurs concernés"),
    "fria": ("Art. 27", "Fundamental rights impact assessment if you are a public body or public service, or use it for credit scoring or life/health insurance pricing", "Analyse d'impact sur les droits fondamentaux si vous êtes un organisme public ou un service public, ou pour le scoring de crédit ou la tarification d'assurance vie/santé"),
    "derogation": ("Art. 6(4)", "Document why the system is not high-risk before release, and register it", "Documenter pourquoi le système n'est pas à haut risque avant la mise sur le marché, et l'enregistrer"),
    "t_chat": ("Art. 50(1)", "Tell people they are talking to an AI", "Informer les personnes qu'elles échangent avec une IA"),
    "t_mark": ("Art. 50(2)", "Mark generated content as AI-generated in a machine-readable way", "Marquer le contenu généré comme produit par une IA, de façon lisible par machine"),
    "t_emotion": ("Art. 50(3)", "Inform people exposed to emotion recognition or biometric categorisation", "Informer les personnes exposées à la reconnaissance des émotions ou à la catégorisation biométrique"),
    "t_deepfake": ("Art. 50(4)", "Disclose deepfakes as artificially generated", "Signaler les hypertrucages comme générés artificiellement"),
    "gpai": ("Art. 53", "General-purpose model provider duties: documentation, copyright policy, training data summary", "Obligations du fournisseur de modèle à usage général : documentation, politique droit d'auteur, résumé des données d'entraînement"),
}
PROVIDER_HR = ["risk", "data", "techdoc", "logs", "instructions", "oversight", "robust", "qms", "conformity", "register", "pmm", "incident"]

TEXT = {
    "en": {
        "cat": {"prohibited": "Prohibited", "high": "High-risk", "limited": "Transparency duties", "minimal": "Minimal risk"},
        "title": "EU AI Act screening and ISO/IEC 42001 gap check",
        "date": "Report date: {d}. First screening to confirm with legal counsel; not legal advice.",
        "inv": "AI systems and their AI Act category",
        "inv_head": "| ID | System | Role | Category | Why | Main deadline |",
        "obl": "Obligations per system",
        "obl_head": "| AI Act | Obligation | Applies from | ISO 42001 work that proves it |",
        "aims": "ISO/IEC 42001 readiness",
        "aims_line": "**AI management system maturity: {p} %** over {n} applicable requirements; {a} actions ({p1} P1, {p2} P2, {p3} P3, {p4} P4).",
        "theme_head": "| Theme | Requirements | Maturity |",
        "reuse": "What your ISO 27001 work already gives you",
        "reuse_line": "{k} of {n} ISO 42001 controls build on an ISO 27001 control you have already implemented or evidenced. Extend those first.",
        "reuse_head": "| ISO 42001 | Requirement | ISO 27001 | ISO 27001 status |",
        "no_gap": "No ISO 27001 gap analysis in this workspace yet (run `gap` first to see what can be reused).",
        "plan": "ISO 42001 actions", "plan_head": "| Priority | Ref | Requirement | Now | Action | Owner | Target |",
        "why": {"prohibited": "Banned practice: {x}", "annex_i": "Safety component of a regulated product ({x})",
                "annex_iii": "Annex III area {n}: {x}", "exception": "Annex III area {n} ({x}) but exception claimed: {e}",
                "profiling": "profiling of people, so the exception cannot apply",
                "transparency": "Interacts with people or generates content", "none": "No high-risk or transparency trigger"},
        "none": "none", "na": "-", "role": {"provider": "provider", "deployer": "deployer", "both": "provider and deployer"},
        "interview_title": "AI Act and ISO 42001 interview sheet",
        "inv_q": ["## Inventory: one row per AI system in ai_systems.csv", "",
                  "- What does the system do, for whom? Do you build it (provider), use it (deployer) or both?",
                  "- Does it do any banned practice (social scoring, manipulation, untargeted face scraping, emotion recognition at work or school, sensitive biometric categorisation, predictive policing)? Write the practice or 'none'.",
                  "- Is it a safety component of a regulated product (medical device, machinery, toy, vehicle...)? Write the product law or 'none'.",
                  "- Is it used in an Annex III area? 1 biometrics, 2 critical infrastructure, 3 education, 4 employment, 5 essential services (credit, insurance, benefits), 6 law enforcement, 7 migration, 8 justice. Write the number or 'none'.",
                  "- If Annex III: does it only do a narrow procedural task, improve a finished human task, detect patterns without replacing human judgement, or prepare an assessment? Write which, or 'none'. Does it profile people (yes/no)?",
                  "- Does it talk with people, generate text/images/audio/video, recognise emotions or create deepfakes? Is the company the provider of a general-purpose model (yes/no)?"],
    },
    "fr": {
        "cat": {"prohibited": "Interdit", "high": "Haut risque", "limited": "Obligations de transparence", "minimal": "Risque minimal"},
        "title": "Analyse AI Act et écarts ISO/IEC 42001",
        "date": "Date du rapport : {d}. Premier filtrage à confirmer avec un conseil juridique ; ce n'est pas un avis juridique.",
        "inv": "Systèmes d'IA et catégorie AI Act",
        "inv_head": "| ID | Système | Rôle | Catégorie | Pourquoi | Échéance principale |",
        "obl": "Obligations par système",
        "obl_head": "| AI Act | Obligation | Applicable depuis / à partir du | Travail ISO 42001 qui le prouve |",
        "aims": "Préparation ISO/IEC 42001",
        "aims_line": "**Maturité du système de management de l'IA : {p} %** sur {n} exigences applicables ; {a} actions ({p1} P1, {p2} P2, {p3} P3, {p4} P4).",
        "theme_head": "| Thème | Exigences | Maturité |",
        "reuse": "Ce que votre travail ISO 27001 vous apporte déjà",
        "reuse_line": "{k} des {n} mesures ISO 42001 s'appuient sur une mesure ISO 27001 déjà mise en œuvre ou prouvée. Étendez-les en premier.",
        "reuse_head": "| ISO 42001 | Exigence | ISO 27001 | Statut ISO 27001 |",
        "no_gap": "Pas encore d'analyse d'écarts ISO 27001 dans ce dossier (lancer `gap` d'abord pour voir ce qui est réutilisable).",
        "plan": "Actions ISO 42001", "plan_head": "| Priorité | Réf. | Exigence | Aujourd'hui | Action | Responsable | Échéance |",
        "why": {"prohibited": "Pratique interdite : {x}", "annex_i": "Composant de sécurité d'un produit réglementé ({x})",
                "annex_iii": "Annexe III domaine {n} : {x}", "exception": "Annexe III domaine {n} ({x}) mais exception invoquée : {e}",
                "profiling": "profilage de personnes, l'exception ne peut donc pas s'appliquer",
                "transparency": "Échange avec des personnes ou génère du contenu", "none": "Aucun critère de haut risque ni de transparence"},
        "none": "aucun", "na": "-", "role": {"provider": "fournisseur", "deployer": "déployeur", "both": "fournisseur et déployeur"},
        "interview_title": "Grille d'entretien AI Act et ISO 42001",
        "inv_q": ["## Inventaire : une ligne par système d'IA dans ai_systems.csv", "",
                  "- Que fait le système, pour qui ? Le développez-vous (fournisseur), l'utilisez-vous (déployeur) ou les deux ?",
                  "- Fait-il une pratique interdite (notation sociale, manipulation, collecte non ciblée de visages, reconnaissance des émotions au travail ou à l'école, catégorisation biométrique sensible, police prédictive) ? Écrire la pratique ou 'none'.",
                  "- Est-ce un composant de sécurité d'un produit réglementé (dispositif médical, machine, jouet, véhicule...) ? Écrire la réglementation ou 'none'.",
                  "- Est-il utilisé dans un domaine de l'annexe III ? 1 biométrie, 2 infrastructures critiques, 3 éducation, 4 emploi, 5 services essentiels (crédit, assurance, prestations), 6 répression, 7 migration, 8 justice. Écrire le numéro ou 'none'.",
                  "- Si annexe III : se limite-t-il à une tâche procédurale étroite, améliore-t-il un travail humain terminé, détecte-t-il des tendances sans remplacer le jugement humain, ou prépare-t-il une évaluation ? Écrire lequel, ou 'none'. Fait-il du profilage de personnes (yes/no) ?",
                  "- Échange-t-il avec des personnes, génère-t-il du texte, des images, du son ou de la vidéo, reconnaît-il des émotions ou crée-t-il des hypertrucages ? L'entreprise fournit-elle un modèle d'IA à usage général (yes/no) ?"],
    },
}


def _read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def requirements():
    return _read(KNOWLEDGE / "iso42001_requirements.csv")


def _yes(v):
    return str(v).strip().lower() in ("yes", "y", "oui", "true", "1")


def _set(v):
    v = str(v or "").strip()
    return "" if v.lower() in ("", "none", "no", "non", "aucun", "-") else v


def classify(s, lang="en"):
    """Return (category, reasons, obligation keys with dates) for one inventory row."""
    t = TEXT[lang]["why"]
    role = s.get("role", "provider").strip().lower() or "provider"
    reasons, obl = [], [("literacy", DATES["literacy"])]
    practice = _set(s.get("prohibited_practice"))
    if practice:
        return "prohibited", [t["prohibited"].format(x=practice)], [("stop", DATES["prohibited"])] + obl
    high, deadline = False, None
    product = _set(s.get("annex_i_product"))
    if product:
        high, deadline = True, DATES["annex_i"]
        reasons.append(t["annex_i"].format(x=product))
    area = _set(s.get("annex_iii_area"))
    if area:
        label = ANNEX_III.get(area, (area, area))[1 if lang == "fr" else 0]
        exception = _set(s.get("art6_3_exception"))
        if exception and not _yes(s.get("profiles_people")):
            reasons.append(t["exception"].format(n=area, x=label, e=exception))
            if role in ("provider", "both"):
                obl.append(("derogation", DATES["annex_iii"]))
        else:
            reason = t["annex_iii"].format(n=area, x=label)
            if exception:
                reason += "; " + t["profiling"]
            reasons.append(reason)
            high, deadline = True, min(deadline or DATES["annex_iii"], DATES["annex_iii"])
    if high:
        if role in ("provider", "both"):
            obl += [(k, deadline) for k in PROVIDER_HR]
        if role in ("deployer", "both"):
            obl += [("deployer", deadline), ("fria", deadline)]
    trans = [("t_chat", "interacts_with_people"), ("t_mark", "generates_synthetic_content"),
             ("t_emotion", "emotion_or_biometric_categorisation"), ("t_deepfake", "deepfake")]
    hits = [k for k, col in trans if _yes(s.get(col))]
    obl += [(k, DATES["transparency"]) for k in hits]
    if _yes(s.get("gpai_model_provider")):
        obl.append(("gpai", DATES["gpai"]))
    if high:
        cat = "high"
    elif hits:
        cat = "limited"
        reasons.append(t["transparency"])
    else:
        cat = "minimal"
        if not reasons:
            reasons.append(t["none"])
    return cat, reasons, obl


def init(ws, lang=None):
    lang = gap._lang(ws, lang)
    for name in ("ai_systems.csv", "aims_gap.csv"):
        if (ws.dir / name).exists():
            raise SystemExit(f"{ws.dir / name} already exists; edit it or delete it first.")
    with open(ws.dir / "ai_systems.csv", "w", newline="", encoding="utf-8") as f:
        safecells.writer(f).writerow(INVENTORY)
    reqs = requirements()
    st = gap.TEXT[lang]["status"]
    with open(ws.dir / "aims_gap.csv", "w", newline="", encoding="utf-8") as f:
        w = safecells.DictWriter(f, fieldnames=gap.FIELDS)
        w.writeheader()
        w.writerows({"id": r["id"], "requirement": gap._field(r, "requirement", lang), "status": st["not started"]} for r in reqs)
    t = TEXT[lang]
    sep = " : " if lang == "fr" else ": "
    md = [f"# {gap._label(ws, lang)}{sep}{t['interview_title']}", "", *t["inv_q"], ""]
    theme = None
    for r in reqs:
        if r["theme"] != theme:
            theme = r["theme"]
            md += ["", f"## ISO 42001 {gap._field(r, 'theme', lang)}", ""]
        md.append(f"- **{r['id']}** {gap._field(r, 'interview_question', lang)}")
    (ws.output / f"ai_interview{gap._sfx(lang)}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return (f"Created ai_systems.csv (inventory), aims_gap.csv ({len(reqs)} ISO 42001 requirements) "
            f"and output/ai_interview{gap._sfx(lang)}.md.")


def _statuses(path):
    rows = _read(path)
    for r in rows:
        s = r["status"].strip().lower()
        r["status"] = gap.FROM_FR.get(s, s)
    bad = [f"{r['id']}: '{r['status']}'" for r in rows if r["status"] not in gap.STATUSES]
    if bad:
        raise SystemExit(f"Unknown status in {path.name}:\n  " + "\n  ".join(bad))
    return rows


def analyse(ws, start=None, lang=None):
    lang = gap._lang(ws, lang)
    t, gt = TEXT[lang], gap.TEXT[lang]
    start = date.fromisoformat(start) if start else date.today()
    for name in ("ai_systems.csv", "aims_gap.csv"):
        if not (ws.dir / name).exists():
            raise SystemExit(f"No {name} yet. Run: assistant.py ai {ws.slug} init")
    systems = _read(ws.dir / "ai_systems.csv")
    reqs = {r["id"]: r for r in requirements()}
    rows = _statuses(ws.dir / "aims_gap.csv")
    status = {r["id"]: r["status"] for r in rows}
    st = gt["status"]
    sep = " : " if lang == "fr" else ": "

    md = [f"# {gap._label(ws, lang)}{sep}{t['title']}", "", t["date"].format(d=start.isoformat()), "",
          f"## {t['inv']}", "", t["inv_head"], "|---|---|---|---|---|---|"]
    details = []
    for s in systems:
        cat, why, obl = classify(s, lang)
        dates = [d for k, d in obl if k != "literacy"]
        main = max(dates).isoformat() if cat == "high" and dates else (min(dates).isoformat() if dates else DATES["literacy"].isoformat())
        role = t["role"].get(s.get("role", "").strip().lower(), s.get("role", ""))
        md.append(f"| {s['id']} | {s['name']} | {role} | **{t['cat'][cat]}** | {'; '.join(why)} | {main} |")
        details.append((s, cat, obl))

    md += ["", f"## {t['obl']}"]
    for s, cat, obl in details:
        md += ["", f"### {s['id']} {s['name']} ({t['cat'][cat]})", "", t["obl_head"], "|---|---|---|---|"]
        for key, when in obl:
            art, en, fr = OBL[key]
            arts = [a.strip() for a in art.replace("Art.", "").split("(")[0].split(",")]
            proof = [f"{i} ({st[status.get(i, 'not started')]})" for i, r in reqs.items()
                     if any(a and a in [x.strip() for x in r["ai_act_link"].replace("Art.", "").split(",")] for a in arts)]
            md.append(f"| {art} | {fr if lang == 'fr' else en} | {when.isoformat()} | {', '.join(proof[:4]) or t['na']} |")

    actions = []
    for r in rows:
        req = reqs[r["id"]]
        p = gap._priority(req, r)
        if p:
            actions.append({"priority": p, "id": r["id"], "requirement": gap._field(req, "requirement", lang),
                            "status": st[r["status"]], "action": gt["action"][r["status"]],
                            "owner": r.get("owner") or gt["to_assign"],
                            "target_date": (start + timedelta(days=gap.DAYS[p])).isoformat()})
    order = list(reqs)
    actions.sort(key=lambda a: (a["priority"], order.index(a["id"])))
    pc = Counter(a["priority"] for a in actions)
    overall = gap._pct(rows)
    applicable = sum(1 for r in rows if r["status"] != "n/a")
    md += ["", f"## {t['aims']}", "",
           t["aims_line"].format(p=gap._num(overall, lang), n=applicable, a=len(actions),
                                 p1=pc.get("P1", 0), p2=pc.get("P2", 0), p3=pc.get("P3", 0), p4=pc.get("P4", 0)),
           "", t["theme_head"], "|---|---|---|"]
    themes = {}
    for r in rows:
        themes.setdefault(gap._field(reqs[r["id"]], "theme", lang), []).append(r)
    md += [f"| {th} | {len(trs)} | {gap._num(gap._pct(trs), lang)} % |" for th, trs in themes.items()]

    md += ["", f"## {t['reuse']}", ""]
    iso_path = ws.dir / "gap.csv"
    if iso_path.exists():
        iso = {r["id"]: r["status"] for r in _statuses(iso_path)}
        linked = [(i, r) for i, r in reqs.items() if r["type"] == "control" and r["iso27001_link"] not in ("", "-")]
        good = [(i, r) for i, r in linked if iso.get(r["iso27001_link"]) in ("implemented", "evidenced")]
        md += [t["reuse_line"].format(k=len(good), n=len(linked)), "", t["reuse_head"], "|---|---|---|---|"]
        md += [f"| {i} | {gap._field(r, 'requirement', lang)} | {r['iso27001_link']} | {st[iso[r['iso27001_link']]]} |" for i, r in good]
    else:
        md.append(t["no_gap"])

    md += ["", f"## {t['plan']}", "", t["plan_head"], "|---|---|---|---|---|---|---|"]
    md += [f"| {a['priority']} | {a['id']} | {a['requirement']} | {a['status']} | {a['action']} | {a['owner']} | {a['target_date']} |"
           for a in actions]
    (ws.output / f"ai_report{gap._sfx(lang)}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    with open(ws.output / f"aims_action_plan{gap._sfx(lang)}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = gap._csv(f, lang)
        w.writerow(list(actions[0]) if actions else ["priority"])
        w.writerows(list(a.values()) for a in actions)

    cats = Counter(c for _, c, _ in details)
    return (f"{ws.label}: {len(systems)} AI systems ({', '.join(f'{n} {k}' for k, n in cats.items())}); "
            f"ISO 42001 maturity {overall} %, {len(actions)} actions; language {lang}.\n"
            f"Wrote output/ai_report{gap._sfx(lang)}.md and aims_action_plan{gap._sfx(lang)}.csv.")
