"""Certification audit readiness: is the client ready for the ISO 27001 Stage 1 and Stage 2 audits?

Usage: assistant.py audit <client> [audit date YYYY-MM-DD] [--fr]
Default audit date: the target date in the profile (first day of that month).

Stage 1 looks at the documents: are the required ones written, complete and approved?
Stage 2 looks at the ISMS running: has it run long enough, with an internal audit, a management review,
training, fresh proof, and no open problem an auditor would raise on day one?

What the client did is recorded in workspaces/<client>/isms_records.csv:
  type,date,reference,by,notes
  type = approval (reference = document ID: ISMS-01, POL-01, SOA, EBIOS-05...), internal_audit, management_review, training, exercise.
Each check is a blocker (likely a major nonconformity) or a watch point (likely a minor one or an observation).
An approved EBIOS RM analysis (assistant.py ebios, EBIOS-05) counts as the risk assessment and treatment plan.
This is a self-check in our own words, not the certification body's checklist.
"""
import csv
import json
from datetime import date, timedelta

from . import gap, register
from .dashboard import _freshness
from . import safecells

REC_COLS = ["type", "date", "reference", "by", "notes"]


def _records(ws):
    p = ws.dir / "isms_records.csv"
    if not p.exists():
        with p.open("w", encoding="utf-8", newline="") as f:
            safecells.writer(f).writerow(REC_COLS)
        return []
    out = []
    with p.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            try:
                r["d"] = date.fromisoformat(r["date"].strip())
            except (KeyError, ValueError):
                continue
            r["type"] = r["type"].strip().lower()
            r["reference"] = r.get("reference", "").strip().upper()
            out.append(r)
    return out


def _audit_date(ws, day):
    if day:
        return date.fromisoformat(day)
    prof = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8")) if (ws.dir / "profile.json").exists() else {"answers": {}}
    t = (prof["answers"].get("target_date") or "").strip()
    try:
        return date.fromisoformat(t + "-01" if len(t) == 7 else t)
    except ValueError:
        return date.today() + timedelta(days=90)


def _written(path):
    """True when the document exists in English or in French (name.md or name_fr.md)."""
    return path.exists() or path.with_name(f"{path.stem}_fr{path.suffix}").exists()


def check(ws, day=None, lang="en"):
    fr = lang == "fr"
    t = lambda en, f_: f_ if fr else en
    ad = _audit_date(ws, day)
    data = register.build(ws, min(ad, date.today()) if ad > date.today() else ad, lang)
    iso = data["iso27001"] or []
    recs = [r for r in _records(ws) if r["d"] <= ad]
    approved = {r["reference"]: r["d"] for r in recs if r["type"] == "approval"}
    isms = ws.output / "isms"
    pol = ws.output / "policies"
    out = []

    def add(stage, ref, what, ok, block, fix):
        out.append({"stage": stage, "ref": ref, "what": what, "ok": bool(ok), "level": "blocker" if block else "watch", "fix": "" if ok else fix})

    def doc(stage, ref, title, docid, key, path):
        have = _written(path)
        add(stage, ref, title, have and docid in approved, True,
            t(f"Approve it and record the approval ({docid}) in isms_records.csv", f"La faire approuver et noter l'approbation ({docid}) dans isms_records.csv")
            if have else t(f"Write it: assistant.py {key} {ws.slug}", f"La rédiger : assistant.py {key} {ws.slug}"))

    # ---- Stage 1: documents
    doc(1, "4.3", t("ISMS scope", "Périmètre du SMSI"), "ISMS-01", "isms", isms / "01_scope.md")
    add(1, "4.1, 4.2", t("Context and interested parties", "Contexte et parties intéressées"), _written(isms / "02_context.md"), True,
        t(f"Run assistant.py isms {ws.slug}", f"Lancer assistant.py isms {ws.slug}"))
    doc(1, "5.2", t("Information security policy", "Politique de sécurité (PSSI)"), "POL-01", "policy", pol / "security.md")
    # an EBIOS RM analysis (output/ebios/, EBIOS-01 to 05) is accepted as the risk assessment and treatment plan
    ebios = ws.output / "ebios"
    has_ebios = _written(ebios / "01_scope_baseline.md") and _written(ebios / "05_risk_treatment.md")
    add(1, "6.1.2", t("Risk assessment method (ISMS method or EBIOS RM)", "Méthode d'appréciation des risques (méthode du SMSI ou EBIOS RM)"),
        _written(isms / "03_risk_method.md") or has_ebios, True,
        t(f"Run assistant.py isms {ws.slug} (or assistant.py ebios {ws.slug})", f"Lancer assistant.py isms {ws.slug} (ou assistant.py ebios {ws.slug})"))
    if has_ebios and "EBIOS-05" in approved:
        add(1, "6.1.3, 8.2, 8.3", t("Risk assessment and treatment plan (EBIOS RM, EBIOS-05 approved)", "Appréciation et plan de traitement des risques (EBIOS RM, EBIOS-05 approuvé)"),
            True, True, "")
    elif has_ebios and "ISMS-04" not in approved:
        add(1, "6.1.3, 8.2, 8.3", t("Risk assessment and treatment plan (EBIOS RM)", "Appréciation et plan de traitement des risques (EBIOS RM)"), False, True,
            t("Have management approve the EBIOS RM treatment and residual risks (EBIOS-05), or the ISMS risk register (ISMS-04), and record it in isms_records.csv",
              "Faire approuver par la direction le traitement et les risques résiduels EBIOS RM (EBIOS-05), ou le registre des risques (ISMS-04), et noter l'approbation dans isms_records.csv"))
    else:
        doc(1, "6.1.3, 8.2, 8.3", t("Risk register and treatment plan", "Registre des risques et plan de traitement"), "ISMS-04", "isms", isms / "04_risk_register.md")
    soa = any(ws.output.glob("soa_draft*.csv")) or _written(isms / "11_soa.md")
    nojust = [r["id"] for r in iso if r["status"] == "n/a" and not (r.get("justification") or "").strip()]
    add(1, "6.1.3 d", t("Statement of Applicability", "Déclaration d'applicabilité"), soa and "SOA" in approved and not nojust, True,
        t(f"Run assistant.py isms {ws.slug}", f"Lancer assistant.py isms {ws.slug}") if not soa else
        t(f"Justify why these controls do not apply: {', '.join(nojust[:6])}", f"Justifier pourquoi ces mesures ne s'appliquent pas : {', '.join(nojust[:6])}") if nojust else
        t("Approve it and record the approval (SOA) in isms_records.csv", "La faire approuver et noter l'approbation (SOA) dans isms_records.csv"))
    add(1, "6.2", t("Security objectives", "Objectifs de sécurité"), _written(isms / "05_objectives.md"), False,
        t(f"Run assistant.py isms {ws.slug}", f"Lancer assistant.py isms {ws.slug}"))
    add(1, "7.5", t("Document register and version control", "Registre des documents et gestion des versions"), _written(isms / "00_document_register.md"), False,
        t(f"Run assistant.py isms {ws.slug}", f"Lancer assistant.py isms {ws.slug}"))
    for kind, ref, en, f_ in [("incident", "A.5.24-A.5.26", "Incident procedure", "Procédure incidents"),
                              ("access", "A.5.15-A.5.18", "Access control policy", "Politique de contrôle d'accès"),
                              ("supplier", "A.5.19-A.5.22", "Supplier security policy", "Politique fournisseurs")]:
        add(1, ref, t(en, f_), _written(pol / f"{kind}.md"), False, t(f"Run assistant.py policy {ws.slug} {kind}", f"Lancer assistant.py policy {ws.slug} {kind}"))
    add(1, "A.5.9", t("Asset inventory", "Inventaire des actifs"), (ws.dir / "assets.csv").exists(), False,
        t(f"Run assistant.py isms {ws.slug} and review assets.csv", f"Lancer assistant.py isms {ws.slug} et relire assets.csv"))
    add(1, "A.5.29, A.5.30", t("Continuity plan and IT recovery plan", "Plan de continuité et plan de reprise informatique"),
        _written(ws.output / "continuity" / "03_continuity_plan.md") and _written(ws.output / "continuity" / "04_it_recovery_plan.md"), False,
        t(f"Run assistant.py continuity {ws.slug} and hold the BIA workshop", f"Lancer assistant.py continuity {ws.slug} et tenir l'atelier BIA"))
    todo = 0
    for folder in (isms, pol):
        for f in folder.glob("*.md") if folder.exists() else []:
            if not f.stem.endswith("_fr"):
                todo += f.read_text(encoding="utf-8").count("[TO COMPLETE")
    add(1, "7.5", t(f"No blanks left in the documents ({todo} found)", f"Aucun blanc dans les documents ({todo} trouvé(s))"), todo == 0, False,
        t("Fill the [TO COMPLETE] markers with the client's facts", "Compléter les marqueurs [À COMPLÉTER] avec les faits du client"))

    # ---- Stage 2: the ISMS running
    start = min([approved[k] for k in ("ISMS-01", "POL-01") if k in approved], default=None)
    months = ((ad - start).days // 30) if start else 0
    add(2, "9, 10", t(f"ISMS running for 3 months or more ({months} so far)", f"SMSI en fonctionnement depuis 3 mois ou plus ({months} à ce jour)"),
        months >= 3, True, t("Start running the ISMS now; plan the audit at least 3 months after the policy and scope are approved",
                             "Faire tourner le SMSI dès maintenant ; prévoir l'audit au moins 3 mois après l'approbation de la politique et du périmètre"))
    ia = [r for r in recs if r["type"] == "internal_audit" and r["d"] >= ad - timedelta(days=365)]
    add(2, "9.2", t("Internal audit done in the last 12 months", "Audit interne réalisé dans les 12 derniers mois"), ia, True,
        t("Run the full internal audit from the audit programme (07) and record it", "Réaliser l'audit interne complet prévu au programme (07) et l'enregistrer"))
    mr = [r for r in recs if r["type"] == "management_review" and (not ia or r["d"] >= max(x["d"] for x in ia))]
    add(2, "9.3", t("Management review held after the internal audit", "Revue de direction tenue après l'audit interne"), mr, True,
        t("Hold the management review (08) with the internal audit results and record it", "Tenir la revue de direction (08) avec les résultats de l'audit interne et l'enregistrer"))
    tr = [r for r in recs if r["type"] == "training" and r["d"] >= ad - timedelta(days=365)]
    add(2, "7.2, 7.3", t("Awareness training delivered and recorded", "Sensibilisation réalisée et enregistrée"), tr, False,
        t("Deliver the training in the plan (06) and keep the attendance list", "Réaliser la formation prévue (06) et garder la feuille de présence"))
    exr = [r for r in recs if r["type"] == "exercise" and r["d"] >= ad - timedelta(days=365)]
    add(2, "A.5.30", t("Continuity exercise held in the last 12 months", "Exercice de continuité réalisé dans les 12 derniers mois"), exr, False,
        t("Run the tabletop exercise (BCM-06) and record it (type exercise)", "Réaliser l'exercice sur table (BCM-06) et l'enregistrer (type exercise)"))
    ns = [r["id"] for r in iso if r["status"] == "not started"]
    add(2, "8.1, 6.1.3", t(f"No applicable requirement left not started ({len(ns)} left)", f"Aucune exigence applicable non commencée ({len(ns)} restante(s))"),
        not ns, len(ns) > 5, t(f"Start these, or justify them in the SoA: {', '.join(ns[:8])}", f"Les lancer ou les justifier dans la DdA : {', '.join(ns[:8])}"))
    fresh = _freshness(iso, ad.isoformat())
    add(2, "9.1", t(f"Proof less than 12 months old ({len(fresh['expired'])} expired by the audit date)", f"Preuves de moins de 12 mois ({len(fresh['expired'])} expirée(s) à la date d'audit)"),
        not fresh["expired"], False, t("Renew: " + ", ".join(x["id"] for x in fresh["expired"][:8]), "Renouveler : " + ", ".join(x["id"] for x in fresh["expired"][:8])))
    exc = [e["id"] for e in register.exceptions(ws, ad) if e["state"] == "expired"]
    add(2, "6.1.3", t("No expired exception", "Aucune dérogation expirée"), not exc, False,
        t(f"Renew or close: {', '.join(exc)}", f"Renouveler ou clore : {', '.join(exc)}"))
    od = [a for a in data["actions"] if a["priority"] == "P1" and a["framework"] == "ISO 27001" and a["due"] and a["due"] < ad.isoformat()]
    add(2, "10.2", t(f"No urgent (P1) ISO 27001 action past its due date ({len(od)})", f"Aucune action urgente (P1) ISO 27001 en retard ({len(od)})"),
        not od, False, t("Close them or record why they moved: " + ", ".join(a["id"] for a in od[:8]), "Les clore ou noter pourquoi elles ont glissé : " + ", ".join(a["id"] for a in od[:8])))
    from . import vulnscan
    sc = vulnscan.latest(ws, min(ad, date.today()))
    vx = [v["name"] for v in (sc or {}).get("findings", []) if v["exploited"]]
    add(2, "A.8.8", t("No exploited flaw left open on the client's systems", "Aucune faille exploitée restée ouverte sur les systèmes du client"),
        sc and not vx, bool(vx), t(f"Fix and rescan: {'; '.join(vx[:4])}", f"Corriger et rescanner : {'; '.join(vx[:4])}") if vx else
        t("Import a recent vulnerability scan (assistant.py scan)", "Importer un scan de vulnérabilités récent (assistant.py scan)"))

    def verdict(stage):
        items = [c for c in out if c["stage"] == stage]
        b = sum(not c["ok"] and c["level"] == "blocker" for c in items)
        w = sum(not c["ok"] and c["level"] == "watch" for c in items)
        return {"ok": sum(c["ok"] for c in items), "n": len(items), "blockers": b, "watch": w, "ready": b == 0}
    return {"audit_date": ad.isoformat(), "checks": out, "stage1": verdict(1), "stage2": verdict(2)}


def run(ws, day=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    t = lambda en, f_: f_ if fr else en
    res = check(ws, day, lang)
    (ws.dir / "checks").mkdir(exist_ok=True)
    (ws.dir / "checks" / "audit_readiness.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    word = lambda v: (t("**Ready**", "**Prêt**") if v["ready"] else t("**Not yet**", "**Pas encore**")) + \
        t(f": {v['ok']}/{v['n']} checks pass, {v['blockers']} blocker(s), {v['watch']} watch point(s)",
          f" : {v['ok']}/{v['n']} points validés, {v['blockers']} bloquant(s), {v['watch']} point(s) d'attention")
    md = [f"# {t('Certification audit readiness', 'Préparation à l’audit de certification')}{' :' if fr else ':'} {ws.name}", "",
          t(f"_ISO 27001 · planned audit date {res['audit_date']} · self-check, not the certification body's checklist_",
            f"_ISO 27001 · date d'audit prévue {res['audit_date']} · autocontrôle, pas la grille de l'organisme de certification_"), "",
          t("**Stage 1** reads the documents. **Stage 2** checks that the ISMS really runs. A blocker is what an auditor would likely raise as a major nonconformity; "
            "a watch point, as a minor one or an observation.",
            "**L'étape 1** examine les documents. **L'étape 2** vérifie que le SMSI fonctionne vraiment. Un point bloquant serait probablement une non-conformité majeure ; "
            "un point d'attention, une non-conformité mineure ou une observation."), "",
          f"- {t('Stage 1 (documents)', 'Étape 1 (documents)')}: {word(res['stage1'])}",
          f"- {t('Stage 2 (in operation)', 'Étape 2 (fonctionnement)')}: {word(res['stage2'])}", ""]
    for st, title in [(1, t("Stage 1: documents", "Étape 1 : documents")), (2, t("Stage 2: the ISMS in operation", "Étape 2 : le SMSI en fonctionnement"))]:
        md += [f"## {title}", "", f"| | {t('Clause', 'Exigence')} | {t('Check', 'Point')} | {t('What to do', 'À faire')} |", "|---|---|---|---|"]
        for c in [c for c in res["checks"] if c["stage"] == st]:
            mark = "✅" if c["ok"] else ("⛔" if c["level"] == "blocker" else "⚠️")
            md.append(f"| {mark} | {c['ref']} | {c['what']} | {c['fix']} |")
        md.append("")
    md += [t("Record approvals, the internal audit, the management review and training in `isms_records.csv` (type, date, reference, by, notes).",
             "Noter les approbations, l'audit interne, la revue de direction et les formations dans `isms_records.csv` (type, date, référence, par, notes).")]
    out = ws.output / f"audit_readiness{gap._sfx(lang)}.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    s1, s2 = res["stage1"], res["stage2"]
    return (f"{ws.label}: Stage 1 {'ready' if s1['ready'] else 'not yet'} ({s1['blockers']} blockers), "
            f"Stage 2 {'ready' if s2['ready'] else 'not yet'} ({s2['blockers']} blockers). Written: output/{out.name}")
