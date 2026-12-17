"""Client dashboard: one offline HTML page built from the evidence register (English or French).

No external files, fonts or scripts: the page can be emailed to a client or printed to PDF.
Colours follow a validated palette: status is an ordered single-hue (blue) ramp, AI Act
categories use the reserved status colours, always with an icon and a label.
"""
import html
import json

from . import gap, register

STR = {
    "en": {
        "title": "Security and compliance dashboard", "prepared": "Prepared by Ahmed Mejbri",
        "report_date": "Report date", "fictional": "Fictional client (demo data)",
        "nav": {"overview": "Overview", "iso": "ISO 27001", "frameworks": "Regulations", "ai": "AI Act",
                "suppliers": "Suppliers", "questionnaires": "Questionnaires", "actions": "Actions", "register": "Evidence register"},
        "readiness": "ISO 27001 readiness", "of_req": "{n} applicable requirements",
        "p1": "Certification blockers", "p1_sub": "P1 actions, due within 30 days",
        "docs": "Required documents", "docs_sub": "written or better, out of {n}",
        "aims": "ISO 42001 readiness", "ai_high": "AI systems needing action", "ai_high_sub": "{p} prohibited, {h} high-risk",
        "sup_t1": "Tier 1 suppliers", "sup_t1_sub": "{r} with high residual risk",
        "next": "Due in the next 30 days", "none_due": "Nothing due in the next 30 days.",
        "iso_title": "ISO 27001 status by theme", "iso_sub": "Share of applicable requirements at each stage. Not applicable lines are excluded.",
        "fw_title": "Regulation coverage through ISO 27001", "fw_sub": "Each requirement is scored from the ISO 27001 controls it maps to. One piece of evidence counts everywhere it applies.",
        "fw_counts": "{m} met · {p} partial · {g} not started", "met_note": "Met = mapped controls implemented or evidenced on average.",
        "ai_title": "AI systems and AI Act category", "ai_sub": "First screening to confirm with legal counsel.",
        "sup_title": "Suppliers", "q_title": "Questionnaires",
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
        "nav": {"overview": "Vue d'ensemble", "iso": "ISO 27001", "frameworks": "Réglementations", "ai": "AI Act",
                "suppliers": "Fournisseurs", "questionnaires": "Questionnaires", "actions": "Actions", "register": "Registre des preuves"},
        "readiness": "Préparation ISO 27001", "of_req": "{n} exigences applicables",
        "p1": "Points bloquants", "p1_sub": "actions P1, à traiter sous 30 jours",
        "docs": "Documents exigés", "docs_sub": "au moins rédigés, sur {n}",
        "aims": "Préparation ISO 42001", "ai_high": "Systèmes d'IA à traiter", "ai_high_sub": "{p} interdit(s), {h} à haut risque",
        "sup_t1": "Fournisseurs de niveau 1", "sup_t1_sub": "{r} avec un risque résiduel élevé",
        "next": "À traiter dans les 30 prochains jours", "none_due": "Rien à traiter dans les 30 prochains jours.",
        "iso_title": "Statut ISO 27001 par thème", "iso_sub": "Part des exigences applicables à chaque étape. Les lignes non applicables sont exclues.",
        "fw_title": "Couverture réglementaire via l'ISO 27001", "fw_sub": "Chaque exigence est notée à partir des mesures ISO 27001 associées. Une preuve compte partout où elle s'applique.",
        "fw_counts": "{m} atteintes · {p} partielles · {g} non commencées", "met_note": "Atteinte = mesures associées mises en œuvre ou prouvées en moyenne.",
        "ai_title": "Systèmes d'IA et catégorie AI Act", "ai_sub": "Premier filtrage à confirmer avec un conseil juridique.",
        "sup_title": "Fournisseurs", "q_title": "Questionnaires",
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
                                     "gap": c["gap"], "n": len(c["items"])})
    if aims:
        p, n = _pct(aims)
        view["kpi"]["aims"] = {"pct": p, "n": n}
        view["aims_themes"] = _themes(aims, lang)
        view["coverage"].append({"name": "ISO 42001", "pct": p, "met": sum((r["score"] or 0) >= 75 for r in aims if r["status"] != "n/a"),
                                 "partial": sum(0 < (r["score"] or 0) < 75 for r in aims if r["status"] != "n/a"),
                                 "gap": sum(r["status"] == "not started" for r in aims), "n": n})
    view["kpi"]["p1"] = sum(a["priority"] == "P1" for a in data["actions"])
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

    payload = json.dumps(view, ensure_ascii=False).replace("</", "<\\/")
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
:root{color-scheme:light;--page:#f9f9f9;--surface:#ffffff;--ink:#191919;--ink-2:#666666;--hair:#e7e7e7;--axis:#c2c2c2;
--ring:rgba(11,11,11,.10);--accent:#1b64be;--hover:rgba(11,11,11,.04);
--s0:#d9d9d9;--s1:#84b9f3;--s2:#519ced;--s3:#2370cd;--s4:#0e3d7e;--bar:#2370cd;
--good:#0aac23;--warn:#fbb315;--serious:#f18a59;--crit:#dc3c3d;--good-ink:#006c10}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])){color-scheme:dark;--page:#0b0b0b;--surface:#191919;
--ink:#efefef;--ink-2:#9c9c9c;--hair:#303030;--axis:#474747;--ring:rgba(255,255,255,.10);--accent:#6aabf1;--hover:rgba(255,255,255,.05);
--s0:#3a3a3a;--s1:#1757ac;--s2:#2370cd;--s3:#338ced;--s4:#84b9f3;--bar:#338ced;--good-ink:#53c556}}
:root[data-theme="dark"]{color-scheme:dark;--page:#0b0b0b;--surface:#191919;--ink:#efefef;--ink-2:#9c9c9c;--hair:#303030;--axis:#474747;
--ring:rgba(255,255,255,.10);--accent:#6aabf1;--hover:rgba(255,255,255,.05);--s0:#3a3a3a;--s1:#1757ac;--s2:#2370cd;--s3:#338ced;--s4:#84b9f3;--bar:#338ced;--good-ink:#53c556}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--page);color:var(--ink);font:14px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none}
.shell{display:grid;grid-template-columns:232px 1fr;min-height:100vh}
aside{position:sticky;top:0;height:100vh;padding:24px 16px;border-right:1px solid var(--hair);background:var(--surface);display:flex;flex-direction:column;gap:20px}
.brand{font-weight:600;font-size:13px;letter-spacing:.02em;color:var(--ink-2);padding:0 8px}
.client{font-size:16px;font-weight:600;padding:0 8px;line-height:1.3}
.tag{display:inline-block;margin:6px 8px 0;font-size:11px;color:var(--ink-2);border:1px solid var(--hair);border-radius:4px;padding:1px 6px}
nav{display:flex;flex-direction:column;gap:2px}
nav a{color:var(--ink-2);padding:6px 8px;border-radius:6px;font-size:13px}
nav a:hover{background:var(--hover);color:var(--ink)}
nav a.on{color:var(--ink);background:var(--hover);font-weight:600}
.side-foot{margin-top:auto;display:flex;flex-direction:column;gap:6px}
button{font:inherit;font-size:12px;color:var(--ink);background:var(--surface);border:1px solid var(--hair);border-radius:6px;padding:5px 10px;cursor:pointer}
button:hover{background:var(--hover)}
main{padding:28px 40px 60px;max-width:1180px;width:100%;min-width:0}
header.top{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px;margin-bottom:24px}
.nowrap{white-space:nowrap}
.scroll table{min-width:760px}
h1{font-size:22px;font-weight:600;margin:0;letter-spacing:-.01em}
.meta{color:var(--ink-2);font-size:13px}
section{margin:0 0 36px;scroll-margin-top:16px}
h2{font-size:15px;font-weight:600;margin:0 0 2px}
.sub{color:var(--ink-2);font-size:13px;margin:0 0 14px;max-width:760px}
.card{background:var(--surface);border:1px solid var(--ring);border-radius:8px;padding:18px 20px}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin-bottom:12px}
.tile .lbl{font-size:12px;color:var(--ink-2)}
.tile .val{font-size:30px;font-weight:600;letter-spacing:-.02em;line-height:1.2;margin-top:4px}
.tile .val small{font-size:15px;font-weight:500;color:var(--ink-2);margin-left:2px}
.tile .hint{font-size:12px;color:var(--ink-2);margin-top:2px}
.split{display:grid;grid-template-columns:1.35fr 1fr;gap:12px}
.legend{display:flex;flex-wrap:wrap;gap:14px;font-size:12px;color:var(--ink-2);margin-bottom:14px}
.legend i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.row{display:grid;grid-template-columns:170px 1fr 56px;align-items:center;gap:14px;padding:7px 0}
.row .name{font-size:13px}
.row .num{text-align:right;font-variant-numeric:tabular-nums;font-size:13px;font-weight:600}
.stack{display:flex;gap:2px;height:14px}
.stack span{display:block;height:100%;min-width:2px}
.stack span:first-child{border-radius:4px 0 0 4px}.stack span:last-child{border-radius:0 4px 4px 0}
.stack span:only-child{border-radius:4px}
.track{position:relative;height:14px;background:var(--hair);border-radius:4px}
.fill{position:absolute;inset:0 auto 0 0;background:var(--bar);border-radius:4px}
.cnt{font-size:12px;color:var(--ink-2);grid-column:2;margin-top:-4px}
details{margin-top:12px}
summary{cursor:pointer;color:var(--accent);font-size:12px}
table{width:100%;border-collapse:collapse;font-size:13px}
th{text-align:left;font-weight:600;color:var(--ink-2);font-size:12px;padding:8px 10px;border-bottom:1px solid var(--hair);background:var(--surface);position:sticky;top:0}
td{padding:8px 10px;border-bottom:1px solid var(--hair);vertical-align:top}
tr:last-child td{border-bottom:0}
tbody tr:hover td{background:var(--hover)}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
.mono{font-variant-numeric:tabular-nums;white-space:nowrap}
.scroll{max-height:520px;overflow:auto;border-radius:8px}
.pill{display:inline-flex;align-items:center;gap:6px;font-size:12px;white-space:nowrap}
.sw{width:9px;height:9px;border-radius:2px;display:inline-block}
.cat svg{width:14px;height:14px;flex:none}
.prio{font-weight:600;font-size:12px;font-variant-numeric:tabular-nums}
.p1{color:var(--crit)}
.tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px}
.seg{display:inline-flex;border:1px solid var(--hair);border-radius:6px;overflow:hidden}
.seg button{border:0;border-radius:0;border-right:1px solid var(--hair)}
.seg button:last-child{border-right:0}
.seg button.on{background:var(--ink);color:var(--surface)}
select,input[type=search]{font:inherit;font-size:13px;color:var(--ink);background:var(--surface);border:1px solid var(--hair);border-radius:6px;padding:5px 8px}
input[type=search]{min-width:220px}
.count{margin-left:auto;font-size:12px;color:var(--ink-2)}
ul.due{list-style:none;margin:0;padding:0}
ul.due li{display:grid;grid-template-columns:34px 1fr auto;gap:10px;padding:9px 0;border-bottom:1px solid var(--hair);font-size:13px}
ul.due li:last-child{border-bottom:0}
.muted{color:var(--ink-2)}
#tip{position:fixed;pointer-events:none;background:var(--ink);color:var(--surface);font-size:12px;padding:6px 8px;border-radius:6px;opacity:0;transition:opacity .08s;z-index:9;max-width:260px}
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

// overview
const K=D.kpi, tiles=[];
if(K.iso) tiles.push([S.readiness,`${fmt(K.iso.pct)}<small>%</small>`,S.of_req.replace('{n}',K.iso.n)]);
tiles.push([S.p1,`${K.p1}`,S.p1_sub]);
if(K.docs) tiles.push([S.docs,`${K.docs.ok}<small>/ ${K.docs.n}</small>`,S.docs_sub.replace('{n}',K.docs.n)]);
if(K.aims) tiles.push([S.aims,`${fmt(K.aims.pct)}<small>%</small>`,S.of_req.replace('{n}',K.aims.n)]);
if(K.ai) tiles.push([S.ai_high,`${K.ai.p+K.ai.h}`,S.ai_high_sub.replace('{p}',K.ai.p).replace('{h}',K.ai.h)]);
if(K.sup) tiles.push([S.sup_t1,`${K.sup.t1}`,S.sup_t1_sub.replace('{r}',K.sup.res)]);
const soon=D.actions.filter(a=>days(a.due,D.date)<=30).slice(0,6);
add('overview',`<div class="tiles">${tiles.map(t=>`<div class="card tile"><div class="lbl">${esc(t[0])}</div><div class="val">${t[1]}</div><div class="hint">${esc(t[2])}</div></div>`).join('')}</div>
<div class="card"><h2>${esc(S.next)}</h2>${soon.length?`<ul class="due">${soon.map(a=>`<li><span class="prio ${a.priority==='P1'?'p1':''}">${a.priority}</span>
<span><b>${esc(a.id)}</b> ${esc(a.requirement)}<br><span class="muted">${esc(a.action)}</span></span>
<span class="mono muted">${esc(a.owner||S.to_assign)} · ${esc(a.due)}</span></li>`).join('')}</ul>`:`<p class="muted">${esc(S.none_due)}</p>`}</div>`);

// ISO 27001 by theme + regulations
function stackRows(themes){return themes.map(t=>{const tot=t.applicable||1;
 return `<div class="row"><div class="name">${esc(t.name)}</div><div class="stack">${D.stages.map(s=>t.counts[s]?`<span data-tip="${esc(t.name)} · ${esc(stLabel(s))}: ${t.counts[s]} / ${t.applicable}" style="width:${t.counts[s]/tot*100}%;background:${sw(s)}"></span>`:'').join('')}</div><div class="num">${fmt(t.pct)}%</div></div>`}).join('');}
function themeTable(themes){return `<details><summary>${esc(S.show_table)}</summary><table><thead><tr><th>${S.cols_theme[0]}</th>${D.stages.map(s=>`<th class="n">${esc(stLabel(s))}</th>`).join('')}<th class="n">${S.cols_theme[2]}</th></tr></thead><tbody>${themes.map(t=>`<tr><td>${esc(t.name)}</td>${D.stages.map(s=>`<td class="n">${t.counts[s]}</td>`).join('')}<td class="n">${fmt(t.pct)}%</td></tr>`).join('')}</tbody></table></details>`;}
const legend=`<div class="legend">${D.stages.map(s=>`<span><i style="background:${sw(s)}"></i>${esc(stLabel(s))}</span>`).join('')}</div>`;
if(D.themes.length||D.coverage.length){
 const left=D.themes.length?`<div class="card"><h2>${esc(S.iso_title)}</h2><p class="sub">${esc(S.iso_sub)}</p>${legend}${stackRows(D.themes)}${themeTable(D.themes)}</div>`:'';
 const right=D.coverage.length?`<div class="card" id="frameworks"><h2>${esc(S.fw_title)}</h2><p class="sub">${esc(S.fw_sub)}</p>${D.coverage.map(c=>`<div class="row" style="grid-template-columns:90px 1fr 56px"><div class="name">${esc(c.name)}</div>
 <div class="track" data-tip="${esc(c.name)}: ${fmt(c.pct)}% · ${esc(S.fw_counts.replace('{m}',c.met).replace('{p}',c.partial).replace('{g}',c.gap))}"><div class="fill" style="width:${c.pct}%"></div></div><div class="num">${fmt(c.pct)}%</div>
 <div class="cnt">${esc(S.fw_counts.replace('{m}',c.met).replace('{p}',c.partial).replace('{g}',c.gap))}</div></div>`).join('')}<p class="sub" style="margin:10px 0 0">${esc(S.met_note)}</p></div>`:'';
 add('iso',`<div class="split">${left}${right}</div>`);
}
if(D.aims_themes.length) M.querySelector('#iso').insertAdjacentHTML('beforeend',`<div class="card" style="margin-top:12px"><h2>ISO 42001</h2>${legend}${stackRows(D.aims_themes)}${themeTable(D.aims_themes)}</div>`);

// AI Act
if(D.ai) add('ai',`<h2>${esc(S.ai_title)}</h2><p class="sub">${esc(S.ai_sub)}</p><div class="card" style="padding:0"><table><thead><tr>${S.cols_ai.map((c,i)=>`<th${i===5?' class="n"':''}>${esc(c)}</th>`).join('')}</tr></thead><tbody>${D.ai.map(a=>`<tr><td class="mono">${esc(a.id)}</td><td>${esc(a.name)}</td><td class="muted">${esc(S.role[a.role]||a.role)}</td><td><span class="pill cat">${ICON[a.category]}${esc(S.cat[a.category])}</span></td><td class="muted">${esc(a.why)}</td><td class="n mono">${esc(a.deadline)}</td></tr>`).join('')}</tbody></table></div>`);

// suppliers
if(D.suppliers) add('suppliers',`<h2>${esc(S.sup_title)}</h2><div class="card" style="padding:0"><table><thead><tr>${S.cols_sup.map((c,i)=>`<th${i>=2&&i<=5?' class="n"':''}>${esc(c)}</th>`).join('')}</tr></thead><tbody>${D.suppliers.map(x=>`<tr><td><b>${esc(x.name)}</b></td><td class="muted">${esc(x.service)}</td><td class="n">${x.tier}</td><td class="n">${x.risks}</td><td class="n">${x.high_risks}</td><td class="n">${x.residual_high}</td><td>${esc(x.owner)}</td></tr>`).join('')}</tbody></table></div>`);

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
 document.getElementById('abody').innerHTML=rows.map(a=>`<tr><td><span class="prio ${a.priority==='P1'?'p1':''}">${a.priority}</span></td><td class="mono">${esc(a.id)}<div class="muted" style="font-size:11px">${esc(a.framework)}</div></td><td>${esc(a.requirement)}</td><td><span class="pill"><span class="sw" style="background:${sw(a.status)}"></span>${esc(stLabel(a.status))}</span></td><td class="muted">${esc(a.action)}</td><td class="nowrap">${esc(a.owner||S.to_assign)}</td><td class="n mono">${esc(a.due)}<div class="muted" style="font-size:11px">${esc(S.in_days.replace('{d}',days(a.due,D.date)))}</div></td></tr>`).join('');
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
 document.getElementById('rbody').innerHTML=rows.map(r=>`<tr><td class="muted" style="white-space:nowrap">${esc(r.fw)}</td><td class="mono">${esc(r.id)}</td><td>${esc(r.req)}</td><td><span class="pill"><span class="sw" style="background:${sw(r.status)};${r.status==='n/a'?'border:1px solid var(--axis)':''}"></span>${esc(stLabel(r.status))}</span></td><td class="muted">${esc(r.evidence)||'<span style="opacity:.5">-</span>'}</td><td>${esc(r.owner)}</td></tr>`).join('');
 document.getElementById('rcount').textContent=S.results.replace('{n}',rows.length);}
['rfw','rst'].forEach(i=>document.getElementById(i).onchange=drawRegister);document.getElementById('rq').oninput=drawRegister;drawRegister();

M.insertAdjacentHTML('beforeend',`<footer>${esc(S.foot)}</footer>`);

// nav with scroll spy
const nav=document.getElementById('nav'), key={overview:'overview',iso:'iso',ai:'ai',suppliers:'suppliers',questionnaires:'questionnaires',actions:'actions',register:'register'};
nav.innerHTML=sections.map(id=>`<a href="#${id}" data-id="${id}">${esc(S.nav[key[id]])}</a>`).join('');
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)nav.querySelectorAll('a').forEach(a=>a.classList.toggle('on',a.dataset.id===e.target.id));}),{rootMargin:'-30% 0px -60% 0px'});
sections.forEach(id=>io.observe(document.getElementById(id)));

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
