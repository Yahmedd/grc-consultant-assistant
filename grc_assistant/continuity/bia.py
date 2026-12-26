"""Business impact analysis (BIA): which activities matter most, how long each can stop, how much data it can lose.

Client file: workspaces/<client>/bia.csv, one line per business activity. A first draft comes from the
profile (sector) and the asset list; every drafted line is marked confirmed=no until the BIA workshop.
Terms: MTPD = maximum tolerable period of disruption (DMIA in French), RTO = recovery time objective
(target, below the MTPD), RPO = recovery point objective, the data loss accepted (PDMA in French).
Impacts are scored 1 (minor) to 4 (severe) on four axes. Wording is my own, not ISO 22301's text.
"""
import csv
from .. import safecells

COLS = ["id", "activity", "owner", "mtpd_hours", "rto_hours", "rpo_hours", "impact_financial", "impact_customers",
        "impact_legal", "impact_reputation", "dependencies", "workaround", "min_staff", "confirmed"]

# (id, EN, FR, MTPD h, RPO h, impacts f/c/l/r, asset keys, supplier names, workaround EN, workaround FR)
FINANCE = [
    ("PAY", "Payment processing", "Traitement des paiements", 4, 0.25, (4, 4, 4, 4), ["hosting", "card", "customer", "staff"], ["Nimbus"],
     "Route payments through the backup path; queue and replay what could not be processed",
     "Basculer sur le chemin de secours ; mettre en file et rejouer ce qui n'a pas pu être traité"),
    ("FRD", "Fraud monitoring", "Surveillance de la fraude", 4, 1, (3, 3, 4, 3), ["hosting", "ai", "customer"], [],
     "Manual review of high-value payments and lower transaction limits until the tool is back",
     "Revue manuelle des paiements importants et plafonds abaissés jusqu'au retour de l'outil"),
    ("SET", "Settlement and reconciliation", "Règlement et rapprochement", 24, 1, (4, 3, 4, 2), ["hosting", "customer"], [],
     "Reconcile from bank statements the next morning", "Rapprocher à partir des relevés bancaires le lendemain matin"),
    ("SUP", "Customer support", "Support client", 24, 24, (2, 3, 1, 3), ["email", "devices", "staff"], ["Sendora"],
     "Phone line, status page and prepared email replies", "Ligne téléphonique, page de statut et réponses e-mail préparées"),
    ("KYC", "Customer onboarding (KYC)", "Entrée en relation (KYC)", 72, 24, (2, 2, 3, 1), ["hosting", "customer"], [],
     "Pause new sign-ups and keep a waiting list", "Suspendre les nouvelles inscriptions et tenir une liste d'attente"),
    ("REG", "Regulatory reporting", "Déclarations réglementaires", 72, 24, (1, 1, 4, 2), ["email", "customer", "staff"], [],
     "Prepare the reports by hand from data exports", "Préparer les déclarations à la main à partir d'exports"),
    ("HR", "Payroll and HR", "Paie et RH", 120, 24, (1, 1, 2, 1), ["hr", "staff"], ["Clarivo"],
     "Repeat last month's payroll and correct it the month after", "Reprendre la paie du mois précédent et corriger le mois suivant"),
]
SAAS = [
    ("SVC", "Customer-facing service (app and API)", "Service client (application et API)", 8, 1, (4, 4, 2, 4), ["hosting", "customer", "ai", "staff"], [],
     "Status page, read-only mode if possible, and proactive messages to key customers",
     "Page de statut, mode lecture seule si possible et messages proactifs aux clients clés"),
    ("SUP", "Customer support", "Support client", 24, 24, (2, 3, 1, 3), ["email", "devices", "staff"], [],
     "Shared mailbox and prepared replies", "Boîte partagée et réponses préparées"),
    ("MOD", "Model training and release", "Entraînement et mise en production des modèles", 72, 24, (2, 2, 1, 1), ["hosting", "ai", "staff"], [],
     "Keep serving the last released model; freeze new releases", "Continuer à servir le dernier modèle publié ; geler les nouvelles versions"),
    ("BIL", "Billing and invoicing", "Facturation", 120, 24, (3, 1, 2, 1), ["email", "customer"], [],
     "Invoice late from the subscription export", "Facturer en différé à partir de l'export des abonnements"),
    ("DEV", "Product development", "Développement produit", 120, 4, (2, 1, 1, 1), ["devices", "hosting", "staff"], [],
     "Work from local copies; no release until the pipeline is back", "Travailler sur des copies locales ; pas de mise en production avant le retour de la chaîne"),
    ("HR", "Payroll and HR", "Paie et RH", 120, 24, (1, 1, 2, 1), ["hr", "staff"], [],
     "Repeat last month's payroll and correct it the month after", "Reprendre la paie du mois précédent et corriger le mois suivant"),
]
FIN_SECTORS = ("payment", "bank", "credit", "insurance", "invest", "emoney", "finance", "fintech")


def _assets(ws):
    p = ws.dir / "assets.csv"
    if not p.exists():
        return []
    with p.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def draft(ws, prof, lead):
    """Write bia.csv from the profile if missing. Returns True when a draft was written."""
    p = ws.dir / "bia.csv"
    if p.exists():
        return False
    sector = (prof["answers"].get("sector") or "").lower()
    tpl = FINANCE if any(s in sector for s in FIN_SECTORS) else SAAS
    assets = _assets(ws)
    rows = []
    for aid, en, _fr, mtpd, rpo, imp, keys, sups, wen, _wfr in tpl:
        deps = [a["id"] for a in assets if a["key"] in keys]
        deps += [a["id"] for a in assets if a["key"] == "supplier" and any(s.lower() in a["name"].lower() for s in sups)]
        rows.append([aid, en, lead, mtpd, max(1, mtpd // 2) if mtpd > 2 else 1, rpo, *imp, ";".join(dict.fromkeys(deps)), wen, "", "no"])
    with p.open("w", encoding="utf-8", newline="") as f:
        w = safecells.writer(f)
        w.writerow(COLS)
        w.writerows(rows)
    return True


def _num(v, default=0.0):
    try:
        return float(str(v).replace(",", "."))
    except ValueError:
        return default


def tier(mtpd):
    return 1 if mtpd <= 4 else 2 if mtpd <= 24 else 3 if mtpd <= 72 else 4


def load(ws, fr=False):
    """Activities with computed tier and criticality, the systems they need (with the strictest RTO/RPO), and the gaps."""
    with (ws.dir / "bia.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    names = {x[1]: x[2] for x in FINANCE + SAAS}  # untouched English defaults -> French
    wk = {x[8]: x[9] for x in FINANCE + SAAS}
    assets = {a["id"]: a for a in _assets(ws)}
    t = lambda en, f_: f_ if fr else en
    acts, gaps = [], []
    for r in rows:
        mtpd, rto, rpo = _num(r["mtpd_hours"]), _num(r["rto_hours"]), _num(r["rpo_hours"])
        imp = [int(_num(r[k], 1)) for k in ("impact_financial", "impact_customers", "impact_legal", "impact_reputation")]
        name = r["activity"]
        if fr:
            name = names.get(name, name)
        work = r.get("workaround", "")
        if fr:
            work = wk.get(work, work)
        a = {"id": r["id"], "name": name, "owner": r.get("owner", ""), "mtpd": mtpd, "rto": rto, "rpo": rpo, "impacts": imp,
             "crit": max(imp), "tier": tier(mtpd), "deps": [d.strip() for d in (r.get("dependencies") or "").split(";") if d.strip()],
             "workaround": work, "min_staff": r.get("min_staff", ""), "confirmed": (r.get("confirmed") or "").strip().lower() in ("yes", "oui")}
        acts.append(a)
        if rto > mtpd:
            gaps.append((a["id"], t(f"RTO ({rto:g} h) is longer than the MTPD ({mtpd:g} h): the target cannot be met by design",
                                    f"La RTO ({rto:g} h) dépasse la DMIA ({mtpd:g} h) : l'objectif est impossible à tenir")))
        if not a["confirmed"]:
            gaps.append((a["id"], t("Draft figures: confirm them with the activity owner in the BIA workshop",
                                    "Chiffres provisoires : à confirmer avec le responsable de l'activité en atelier BIA")))
        if a["tier"] == 1 and not str(a["min_staff"]).strip():
            gaps.append((a["id"], t("Critical activity with no minimum staff defined: who must be available to run it in degraded mode?",
                                    "Activité critique sans effectif minimum : qui doit être disponible pour la faire tourner en mode dégradé ?")))
    acts.sort(key=lambda a: (a["tier"], -a["crit"], a["mtpd"]))
    systems = {}
    for a in acts:
        for d in a["deps"]:
            s = assets.get(d, {"id": d, "name": d, "type": "", "key": ""})
            if s.get("key") in ("staff",):
                continue
            x = systems.setdefault(d, {"id": d, "name": s["name"], "type": s.get("type", ""), "key": s.get("key", ""),
                                       "rto": a["rto"], "rpo": a["rpo"], "for": []})
            x["rto"], x["rpo"] = min(x["rto"], a["rto"]), min(x["rpo"], a["rpo"])
            x["for"].append(a["id"])
    sysl = sorted(systems.values(), key=lambda s: (s["rto"], s["rpo"]))
    for s in sysl:
        if s["key"] == "supplier" and s["rto"] <= 24:
            gaps.append((s["id"], t(f"{s['name']} must be back within {s['rto']:g} h: put that recovery time and a tested exit plan in the contract",
                                    f"{s['name']} doit être rétabli sous {s['rto']:g} h : inscrire ce délai et un plan de sortie testé dans le contrat")))
        if s["type"] in ("System", "Information", "Système") and s["rpo"] < 1:
            gaps.append((s["id"], t(f"{s['name']}: data loss limited to {s['rpo'] * 60:g} min needs continuous replication, not only nightly backups",
                                    f"{s['name']} : une perte limitée à {s['rpo'] * 60:g} min exige une réplication continue, pas seulement des sauvegardes nocturnes")))
    return acts, sysl, gaps
