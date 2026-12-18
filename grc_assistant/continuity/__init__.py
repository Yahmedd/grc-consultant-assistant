"""Business continuity pack: BIA, strategies, continuity plan (PCA), IT recovery plan (PRA), crisis cell, exercise.

Usage: assistant.py continuity <client> [date] [--fr]
Reads the shared client files (profile.json, assets.csv, isms_records.csv, the latest scan) and writes
output/continuity/ (BCM-01 to BCM-06 and continuity_registers.xlsx). Its own client file is bia.csv,
drafted on first run. Covers ISO 27001 A.5.29, A.5.30 and A.8.13, the ISO 22301 BIA / strategy / plan /
exercise steps, and DORA Art. 11-12 for financial entities. My own wording.
"""
import csv
import json
from datetime import date

from .. import docmeta, gap
from . import bia, exercise, plans


def run(ws, day=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    t = lambda en, f_: f_ if fr else en
    if not (ws.dir / "profile.json").exists():
        return "Run the intake first: assistant.py intake " + ws.slug
    d = date.fromisoformat(day) if day else date.today()
    prof = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8"))
    lead = docmeta.lead(prof["answers"], fr)
    drafted = bia.draft(ws, prof, docmeta.lead(prof["answers"], False))
    acts, sysl, gaps = bia.load(ws, fr)
    from .. import incident, vulnscan
    from ..intake import tr
    clocks = incident.clocks(prof, lang)
    p2 = {**prof, "regulators": [tr(r, lang) for r in prof.get("regulators", [])]}
    last = None
    rp = ws.dir / "isms_records.csv"
    if rp.exists():
        with rp.open(encoding="utf-8-sig") as f:
            ex = [r["date"] for r in csv.DictReader(f) if r.get("type", "").strip().lower() == "exercise"]
        last = max(ex) if ex else None
    title, exbody = exercise.build(ws, acts, sysl, fr, vulnscan.latest(ws, d), last)
    fin = any(a["key"] == "dora" for a in prof["applies"])

    imp = [t("Financial", "Financier"), t("Customers", "Clients"), t("Legal", "Juridique"), t("Reputation", "Image")]
    bia_body = [t("Each business activity, how long it can stop (MTPD), the recovery target (RTO, always below the MTPD) and the data loss it can accept (RPO). "
                  "Impacts are scored 1 (minor) to 4 (severe). Figures marked as drafts must be confirmed with each activity owner.",
                  "Chaque activité, le temps d'arrêt qu'elle supporte (DMIA), l'objectif de reprise (RTO, toujours sous la DMIA) et la perte de données acceptée (PDMA). "
                  "Les impacts sont notés de 1 (mineur) à 4 (grave). Les chiffres provisoires sont à confirmer avec chaque responsable d'activité."), ""]
    if drafted:
        bia_body += [t(f"First draft written to workspaces/{ws.slug}/bia.csv from the sector and the asset list.",
                       f"Premier projet écrit dans workspaces/{ws.slug}/bia.csv à partir du secteur et de l'inventaire des actifs."), ""]
    bia_body += plans._tbl([t("Tier", "Niveau"), "ID", t("Activity", "Activité"), t("MTPD", "DMIA"), "RTO", t("RPO", "PDMA"), *imp,
                            t("Depends on", "Dépend de"), t("Confirmed", "Confirmé")],
                           [[f"T{a['tier']}", a["id"], a["name"], plans.hrs(a["mtpd"], fr), plans.hrs(a["rto"], fr), plans.hrs(a["rpo"], fr), *a["impacts"],
                             ", ".join(a["deps"]), t("yes", "oui") if a["confirmed"] else t("draft", "provisoire")] for a in acts])
    docs = {
        "01_bia": (t("Business impact analysis", "Analyse d'impact sur l'activité (BIA)"), "ISO 22301 8.2.2, ISO 27001 A.5.30", bia_body),
        "02_strategies": (t("Continuity strategies", "Stratégies de continuité"), "ISO 22301 8.3" + (", DORA Art. 11" if fin else ""), plans.strategies(acts, sysl, gaps, fr)),
        "03_continuity_plan": (t("Business continuity plan", "Plan de continuité d'activité (PCA)"), "ISO 22301 8.4, ISO 27001 A.5.29" + (", DORA Art. 11" if fin else ""),
                               plans.pca(acts, clocks, fr)),
        "04_it_recovery_plan": (t("IT disaster recovery plan", "Plan de reprise informatique (PRA)"), "ISO 27001 A.5.30, A.8.13, A.8.14" + (", DORA Art. 11-12" if fin else ""),
                                plans.pra(sysl, acts, fr)),
        "05_crisis_management": (t("Crisis management", "Gestion de crise"), "ISO 22301 8.4.2, ISO 27001 A.5.26", plans.crisis(p2, lead, sysl, fr)),
        "06_exercise": (t("Continuity exercise", "Exercice de continuité"), "ISO 22301 8.5, ISO 27001 A.5.30" + (", DORA Art. 11(6)" if fin else ""), exbody),
    }
    out = ws.output / "continuity"
    out.mkdir(parents=True, exist_ok=True)
    sfx = gap._sfx(lang)
    for i, (key, (ttl, covers, body)) in enumerate(docs.items(), 1):
        head = docmeta.header(ttl, ws.name, f"BCM-{i:02d}", d.isoformat(), lead, covers, fr, ws.fictional)
        (out / f"{key}{sfx}.md").write_text("\n".join(head + body + docmeta.history(d.isoformat(), lead, fr)) + "\n", encoding="utf-8")
    from ..isms import _xlsx
    _xlsx(out / f"continuity_registers{sfx}.xlsx", [
        (t("BIA", "BIA"), [t("Tier", "Niveau"), "ID", t("Activity", "Activité"), t("MTPD (h)", "DMIA (h)"), "RTO (h)", t("RPO (h)", "PDMA (h)"), *imp,
                           t("Depends on", "Dépend de"), t("Degraded mode", "Mode dégradé"), t("Owner", "Responsable")],
         [[a["tier"], a["id"], a["name"], a["mtpd"], a["rto"], a["rpo"], *a["impacts"], ", ".join(a["deps"]), a["workaround"], a["owner"]] for a in acts], None),
        (t("Recovery order", "Ordre de reprise"), ["#", t("System", "Système"), "RTO (h)", t("RPO (h)", "PDMA (h)"), t("Needed by", "Nécessaire pour")],
         [[i + 1, f"{s['id']} {s['name']}", s["rto"], s["rpo"], ", ".join(dict.fromkeys(s["for"]))] for i, s in enumerate(sysl)], None),
        (t("Gaps", "Écarts"), [t("Item", "Élément"), t("Gap", "Écart")], [list(g) for g in gaps], None),
    ])
    t1 = sum(a["tier"] == 1 for a in acts)
    return (f"{ws.label}: " + t(f"continuity pack: {len(acts)} activities ({t1} can stop 4 h at most), {len(sysl)} systems to recover, {len(gaps)} gaps. "
                                f"Exercise: {title}. Written: output/continuity/",
                                f"pack continuité : {len(acts)} activités ({t1} supportent 4 h d'arrêt au plus), {len(sysl)} systèmes à reprendre, {len(gaps)} écarts. "
                                f"Exercice : {title}. Écrit : output/continuity/"))
