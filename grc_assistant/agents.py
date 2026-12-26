"""AI agent register and risk checks for one client workspace (English or French).

Steps:
  1. `agents <slug> init` writes ai_agents.csv (one row per agent) and an agents/ folder;
  2. the consultant fills the register with the client, and drops into agents/ the files the client
     exports: agent instructions (.md, .txt) and MCP configuration files (.json);
  3. `agents <slug>` checks each agent, finds configuration files and connections nobody declared,
     and drafts the questions to send to each owner. Their answers go back into ai_agents.csv.

Nothing is scanned on the client's systems, nothing is sent, and no secret is ever copied into a
report: only the file, the line and the kind of secret.
"""
import csv
import json
import re
from collections import Counter
from datetime import date
from urllib.parse import urlsplit

from . import gap
from .workspace import inside
from . import safecells

FIELDS = ["id", "name", "platform", "purpose", "creator", "creator_active", "owner", "audience", "permissions",
          "justification", "reads_untrusted", "private_data", "human_check", "connections", "last_used", "owner_confirmed",
          "approval", "instructions_file", "config_file", "notes"]
# a blank here means "we do not know yet": it is reported and asked, never read as "no problem"
MUST_ANSWER = ["creator_active", "owner", "audience", "permissions", "reads_untrusted", "private_data", "last_used", "approval"]
AUDIENCE = ("private", "team", "org", "public")
APPROVAL = ("approved", "allowed", "in review", "not permitted")
READ, WRITE = {"read", "search"}, {"write", "create", "update"}
OUTBOUND, DESTRUCTIVE = {"send", "publish"}, {"delete", "admin", "execute", "pay"}
ACTIONS = READ | WRITE | OUTBOUND | DESTRUCTIVE
DORMANT_DAYS = 90
SEVERITY = ("high", "medium", "low")

# check -> (OWASP risk, ISO 42001, ISO 27001, what to do EN, FR). The mapping is mine, not an official one.
CHECKS = {
    "hijack": ("ASI01", "A.9.4", "A.8.12",
               "Remove one of the three (outside content, private data, sending), or have a person check before anything leaves",
               "Supprimer l'un des trois (contenu extérieur, données privées, envoi), ou faire vérifier par une personne avant tout envoi"),
    "hidden": ("ASI01", "A.6.2.4", "A.8.7", "Remove the invisible characters and find out who added them",
               "Supprimer les caractères invisibles et trouver qui les a ajoutés"),
    "open": ("ASI03", "A.9.2", "A.5.15", "Limit access to the people who need it", "Limiter l'accès aux personnes qui en ont besoin"),
    "permissions": ("ASI02", "A.9.4", "A.8.2", "Reduce to read-only, or have the owner write why it is needed",
                    "Réduire à la lecture seule, ou faire écrire la raison par le responsable"),
    "secret": ("ASI03", "A.6.2.3", "A.5.17", "Revoke the secret, create a new one and keep it in a vault",
               "Révoquer le secret, en créer un nouveau et le garder dans un coffre"),
    "personal": ("LLM02", "A.4.3", "A.5.34", "Confirm whether it is personal data and remove it from the file",
                 "Confirmer s'il s'agit de données personnelles et les retirer du fichier"),
    "cleartext": ("ASI07", "A.10.3", "A.8.24", "Use HTTPS or stop the connection", "Passer en HTTPS ou couper la connexion"),
    "no_auth": ("ASI07", "A.10.3", "A.8.5", "Confirm how the server authenticates; require it if it does not",
                "Confirmer comment le serveur authentifie ; l'exiger si ce n'est pas le cas"),
    "unpinned": ("ASI04", "A.10.3", "A.5.21", "Fix the exact version after checking the publisher",
                 "Fixer la version exacte après avoir vérifié l'éditeur"),
    "dormant": ("ASI03", "A.6.2.6", "A.5.18", "Remove its access, or have the owner confirm it is still needed",
                "Retirer ses accès, ou faire confirmer son utilité par le responsable"),
    "orphan": ("ASI03", "A.3.2", "A.5.16", "Check whose account it runs under and move it to an active owner",
               "Vérifier sous quel compte il tourne et le confier à un responsable présent"),
    "no_owner": ("ASI10", "A.3.2", "A.5.9", "Name one accountable person", "Nommer une personne responsable"),
    "banned": ("ASI10", "A.9.2", "A.5.10", "Stop it and remove its access", "L'arrêter et retirer ses accès"),
    "unapproved": ("ASI10", "A.9.2", "A.5.10", "Decide: approve, allow or refuse", "Décider : approuver, autoriser ou refuser"),
    "undeclared": ("ASI10", "A.4.4", "A.5.9", "Find who uses it and add it to the register",
                   "Trouver qui l'utilise et l'ajouter au registre"),
}

TEXT = {
    "en": {
        "sev": {s: s for s in SEVERITY}, "yes": "yes", "none": "none", "sep": ": ",
        "title": "AI agent register and risk checks",
        "intro": "Report date: {d}. Based on what the client declared and exported; an agent nobody declared and that left no file here is not in this report.",
        "summary": "**{n} agents, {f} findings** ({h} high, {m} medium, {l} low). {c} agent(s) without any finding or missing answer.",
        "register": "Register", "reg_head": "| ID | Agent | Owner | Who can use it | Access | Status | Findings | Missing answers |",
        "findings": "Findings", "find_head": "| Severity | Agent | Finding | What to do | OWASP | ISO 42001 | ISO 27001 |",
        "note": "OWASP references: Top 10 for Agentic Applications 2026 (ASI) and Top 10 for LLM Applications 2025 (LLM). The mapping to ISO controls is my own reading.",
        "cols": ["severity", "agent_id", "agent", "check", "finding", "action", "owner", "owasp", "iso42001", "iso27001"],
        "q_title": "Questions for agent owners (drafts, nothing has been sent)",
        "q_nobody": "No owner yet: to ask management",
        "q_hello": "Hello, we are listing the AI agents used in the company. Can you answer for the ones below?",
        "q_std": ["Is it still needed, and for what?", "Is every access listed here necessary? If yes, why?"],
        "q_access": "Access", "q_missing": "Please also tell us", "q_fix": "To fix",
        "undeclared_owner": "(not in the register)",
        "field": {"creator_active": "is its creator still in the company", "owner": "who is responsible for it", "audience": "who can use it",
                  "permissions": "what it can access", "reads_untrusted": "does it read content from outside (emails, web, client files)",
                  "private_data": "can it see confidential or personal data", "last_used": "when it was last used", "approval": "its approval status"},
        "msg": {
            "hijack": "Reads outside content, sees private data and can send it out: hidden instructions in a document or email could leak data",
            "hidden": "Invisible characters in {f}, line {n}: they can carry hidden instructions",
            "open_public": "Anyone on the internet can use it", "open_org": "The whole company can use it and it can change or send data",
            "permissions": "Can {a} with no written reason", "secret": "{k} written in {f}, {n}", "personal": "{k} in {f}, line {n}",
            "cleartext": "Connection '{s}' is not encrypted (http)", "no_auth": "Connection '{s}': no authentication visible in the configuration",
            "unpinned": "Connection '{s}' installs '{p}' without a fixed version", "dormant": "Not used for {n} days but keeps its access",
            "orphan": "Its creator has left the company", "no_owner": "Nobody is responsible for it",
            "banned": "Not permitted, but used {n} days ago", "unapproved": "Used without a decision ({s})",
            "undeclared_server": "Connection '{s}' is in {f} but not in the register", "undeclared_file": "{f} belongs to no agent in the register"},
        "kind": {"secret": "Possible secret", "key": "Private key", "token": "Access token", "url": "Secret in a web address",
                 "email": "Email address", "phone": "Phone number", "iban": "Bank account number"},
        "line": "line {n}", "at": "field '{n}'",
    },
    "fr": {
        "sev": {"high": "élevée", "medium": "moyenne", "low": "faible"}, "yes": "oui", "none": "aucun", "sep": " : ",
        "title": "Registre des agents IA et contrôles de risque",
        "intro": "Date du rapport : {d}. Fondé sur ce que le client a déclaré et exporté ; un agent que personne n'a déclaré et qui n'a laissé aucun fichier ici n'est pas dans ce rapport.",
        "summary": "**{n} agents, {f} constats** ({h} élevés, {m} moyens, {l} faibles). {c} agent(s) sans constat ni réponse manquante.",
        "register": "Registre", "reg_head": "| ID | Agent | Responsable | Qui peut l'utiliser | Accès | Statut | Constats | Réponses manquantes |",
        "findings": "Constats", "find_head": "| Gravité | Agent | Constat | À faire | OWASP | ISO 42001 | ISO 27001 |",
        "note": "Références OWASP : Top 10 for Agentic Applications 2026 (ASI) et Top 10 for LLM Applications 2025 (LLM). Le lien avec les mesures ISO est ma propre lecture.",
        "cols": ["gravité", "id_agent", "agent", "contrôle", "constat", "action", "responsable", "owasp", "iso42001", "iso27001"],
        "q_title": "Questions aux responsables d'agents (brouillons, rien n'a été envoyé)",
        "q_nobody": "Pas encore de responsable : à demander à la direction",
        "q_hello": "Bonjour, nous recensons les agents IA utilisés dans l'entreprise. Pouvez-vous répondre pour ceux-ci ?",
        "q_std": ["Est-il toujours utile, et pour quoi ?", "Chaque accès listé est-il nécessaire ? Si oui, pourquoi ?"],
        "q_access": "Accès", "q_missing": "Merci de préciser aussi", "q_fix": "À corriger",
        "undeclared_owner": "(absent du registre)",
        "field": {"creator_active": "son créateur est-il toujours dans l'entreprise", "owner": "qui en est responsable", "audience": "qui peut l'utiliser",
                  "permissions": "à quoi il a accès", "reads_untrusted": "lit-il du contenu extérieur (emails, web, fichiers clients)",
                  "private_data": "voit-il des données confidentielles ou personnelles", "last_used": "sa dernière utilisation", "approval": "son statut d'approbation"},
        "msg": {
            "hijack": "Lit du contenu extérieur, voit des données privées et peut les envoyer : des instructions cachées dans un document ou un email pourraient faire fuir des données",
            "hidden": "Caractères invisibles dans {f}, ligne {n} : ils peuvent porter des instructions cachées",
            "open_public": "N'importe qui sur internet peut l'utiliser", "open_org": "Toute l'entreprise peut l'utiliser et il peut modifier ou envoyer des données",
            "permissions": "Droits sans raison écrite : {a}", "secret": "{k} dans {f}, {n}", "personal": "{k} dans {f}, ligne {n}",
            "cleartext": "La connexion « {s} » n'est pas chiffrée (http)", "no_auth": "Connexion « {s} » : aucune authentification visible dans la configuration",
            "unpinned": "La connexion « {s} » installe « {p} » sans version fixée", "dormant": "Inutilisé depuis {n} jours mais garde ses accès",
            "orphan": "Son créateur a quitté l'entreprise", "no_owner": "Personne n'en est responsable",
            "banned": "Interdit, mais utilisé il y a {n} jours", "unapproved": "Utilisé sans décision ({s})",
            "undeclared_server": "La connexion « {s} » est dans {f} mais pas dans le registre", "undeclared_file": "{f} ne correspond à aucun agent du registre"},
        "kind": {"secret": "Secret possible", "key": "Clé privée", "token": "Jeton d'accès", "url": "Secret dans une adresse web",
                 "email": "Adresse email", "phone": "Numéro de téléphone", "iban": "Numéro de compte bancaire"},
        "line": "ligne {n}", "at": "champ « {n} »",
        "audience": {"private": "une personne", "team": "équipe", "org": "entreprise", "public": "public"},
        "approval": {"approved": "approuvé", "allowed": "autorisé", "in review": "en revue", "not permitted": "interdit"},
        "action": {"read": "lecture", "search": "recherche", "write": "écriture", "create": "création", "update": "modification", "send": "envoi",
                   "publish": "publication", "delete": "suppression", "admin": "administration", "execute": "exécution", "pay": "paiement"},
    },
}

# a value that points to a vault or an environment variable is the right way to do it, not a secret
REFERENCE = re.compile(r"^\s*(?:(?:Bearer|Basic|Token)\s+)?(?:\$\{[^}]+\}|\$[A-Z_][A-Z0-9_]*|\{\{[^}]+\}\}|<[^>]+>|%[A-Z_]+%|)\s*$", re.I)
TOKEN = re.compile(r"\b(?:sk-[\w-]{16,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|glpat-[\w-]{16,}|xox[abprs]-[\w-]{10,}|AKIA[0-9A-Z]{16}|AIza[\w-]{30,}|eyJ[\w-]{10,}\.[\w-]{10,}\.[\w-]+)")
PRIVATE_KEY = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")
NAMED = re.compile(r"(?:password|passwd|mot de passe|secret|api[ _-]?key|clé api|access[ _-]?token)[\"']?\s*(?:[=:]\s*[\"']?|(?:is|est)\s+[\"']?(?=\S*\d))([^\s\"',;]{6,})", re.I)
SECRET_NAME = re.compile(r"key|token|secret|password|passwd|authorization|credential", re.I)
SECRET_FLAG = re.compile(r"^--?[\w-]*(?:key|token|secret|password)[\w-]*(?:=(.*))?$", re.I)
SECRET_URL = re.compile(r"://[^/\s:@]+:(?P<a>[^/\s@]+)@|[?&](?:[\w-]*(?:key|token|secret|password)[\w-]*)=(?P<b>[^&\s]+)", re.I)
HIDDEN = re.compile("[\u200b\u202a-\u202e\u2060-\u2064\U000e0000-\U000e007f]")
PERSONAL = {"email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"), "phone": re.compile(r"(?<!\w)\+\d{1,3}(?:[ .-]?\d{2,4}){3,5}\b"),
            "iban": re.compile(r"\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){3,7}(?: ?[A-Z0-9]{1,3})?\b")}
NOT_SECRET = re.compile(r"[\d.]+|true|false", re.I)  # MAX_TOKENS=4000 is a setting, not a secret
LOCAL = ("localhost", "127.0.0.1", "::1")


def _list(v):
    v = (v or "").strip()
    return [] if v.lower() in ("", "none", "aucun", "-") else [x.strip() for x in v.split(";") if x.strip()]


def _actions(row):
    return {p.rsplit(":", 1)[-1].strip().lower() for p in _list(row["permissions"])}


def _day(row, field):
    v = row[field].strip()
    try:
        return date.fromisoformat(v) if v else None
    except ValueError:
        raise SystemExit(f"ai_agents.csv, {row['id']}: {field} must be a date like 2026-12-31, not '{v}'.")


def load(ws):
    path = ws.dir / "ai_agents.csv"
    if not path.exists():
        raise SystemExit(f"No ai_agents.csv yet. Run: assistant.py agents {ws.slug} init")
    rows, bad, seen = [], [], set()
    for raw in gap._read(path):
        r = {f: (raw.get(f) or "").strip() for f in FIELDS}
        if not r["id"] or r["id"] in seen:
            bad.append(f"id '{r['id']}' is empty or used twice")
        seen.add(r["id"])
        for f, allowed in (("audience", AUDIENCE), ("approval", APPROVAL), ("creator_active", ("yes", "no")),
                           ("reads_untrusted", ("yes", "no")), ("private_data", ("yes", "no")), ("human_check", ("yes", "no"))):
            r[f] = r[f].lower()
            if r[f] and r[f] not in allowed:
                bad.append(f"{r['id']}: {f} '{r[f]}' (use {', '.join(allowed)})")
        bad += [f"{r['id']}: permission '{a}' (use scope:action with {', '.join(sorted(ACTIONS))})" for a in sorted(_actions(r) - ACTIONS)]
        rows.append(r)
    if bad:
        raise SystemExit("ai_agents.csv needs a correction:\n  " + "\n  ".join(bad))
    return rows


def scan_text(text):
    """Yield (check, kind, line number) for secrets, personal data and hidden characters in agent instructions."""
    for n, line in enumerate(text.splitlines(), 1):
        named = NAMED.search(line)
        if PRIVATE_KEY.search(line):
            yield "secret", "key", n
        elif TOKEN.search(line):
            yield "secret", "token", n
        elif any(not REFERENCE.match(m["a"] or m["b"]) for m in SECRET_URL.finditer(line)):
            yield "secret", "url", n
        elif named and not REFERENCE.match(named[1]):
            yield "secret", "secret", n
        plain = re.sub(r"\S+://\S+", "", line)  # user:password@host in a web address is not an email
        for kind, rx in PERSONAL.items():
            if rx.search(plain):
                yield "personal", kind, n
        if HIDDEN.search(line):
            yield "hidden", None, n


def servers(path):
    """MCP servers of one configuration file (Claude and Cursor use mcpServers, VS Code uses servers)."""
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        found = data.get("mcpServers", data.get("servers"))
        if not isinstance(found, dict) or not all(isinstance(s, dict) for s in found.values()):
            raise ValueError("no mcpServers or servers section")
    except (ValueError, AttributeError) as e:
        raise SystemExit(f"{path.name} is not a readable MCP configuration: {e}")
    return found


def _exposed(value):
    return not REFERENCE.match(value) and not NOT_SECRET.fullmatch(value)


def _package(server):
    """Package that npx or uvx would download without a fixed version, or None."""
    command = re.split(r"[\\/]", str(server.get("command", "")))[-1].lower()
    if re.sub(r"\.(cmd|exe)$", "", command) not in ("npx", "uvx", "bunx"):
        return None
    pkg = next((str(a) for a in server.get("args", []) if not str(a).startswith("-")), None)
    if not pkg:
        return None
    version = re.split(r"@|==", pkg.lstrip("@"), maxsplit=1)[1:]
    return None if version and re.match(r"\d+\.\d", version[0]) else pkg


def scan_server(name, server):
    """Yield (check, message values) for one MCP server."""
    env, headers = server.get("env") or {}, server.get("headers") or {}
    for where, values in (("env", env), ("headers", headers)):
        for k, v in values.items():
            if (SECRET_NAME.search(k) and _exposed(str(v))) or TOKEN.search(str(v)):
                yield "secret", {"k": "token" if TOKEN.search(str(v)) else "secret", "at": f"{name}.{where}.{k}"}
    args = [str(a) for a in server.get("args", [])]
    for i, a in enumerate(args):
        flag = SECRET_FLAG.match(a)
        value = (flag[1] if flag[1] is not None else "".join(args[i + 1:i + 2])) if flag else ""
        if TOKEN.search(a) or (value and _exposed(value)):
            yield "secret", {"k": "secret", "at": f"{name}.args"}
            break
    url = str(server.get("url", ""))
    if url:
        in_url = [m["a"] or m["b"] for m in SECRET_URL.finditer(url)]
        if any(not REFERENCE.match(v) for v in in_url):
            yield "secret", {"k": "url", "at": f"{name}.url"}
        parts = urlsplit(url)
        if parts.hostname not in LOCAL:
            if parts.scheme == "http":
                yield "cleartext", {"s": name}
            if not in_url and not any(SECRET_NAME.search(k) for k in headers):
                yield "no_auth", {"s": name}
    pkg = _package(server)
    if pkg:
        yield "unpinned", {"s": name, "p": pkg}


def check(rows, folder, today, lang="en"):
    """Every finding, most severe first: dicts with severity, agent id, check and message."""
    t, out = TEXT[lang], []
    m = t["msg"]

    def add(sev, row, chk, msg):
        out.append({"severity": sev, "id": row["id"] if row else "-", "name": row["name"] if row else t["undeclared_owner"],
                    "owner": row["owner"] if row else "", "check": chk, "message": msg})

    def config(row, name):
        found = servers(_file(folder, name, row))
        for s, server in found.items():
            for chk, v in scan_server(s, server):
                if chk == "secret":
                    v = {"k": t["kind"][v["k"]], "f": name, "n": t["at"].format(n=v["at"])}
                add({"secret": "high", "cleartext": "high"}.get(chk, "medium"), row, chk, m[chk].format(**v))
        return found

    for r in rows:
        acts, used, confirmed = _actions(r), _day(r, "last_used"), _day(r, "owner_confirmed")
        idle = max((today - used).days, 0) if used else None
        can_change = acts - READ
        # an agent that runs commands or drives a browser can send data out too
        if r["reads_untrusted"] == r["private_data"] == "yes" and acts & (OUTBOUND | {"execute"}) and r["human_check"] != "yes":
            add("high", r, "hijack", m["hijack"])
        if r["audience"] == "public":
            add("high" if can_change or r["private_data"] == "yes" else "low", r, "open", m["open_public"])
        elif r["audience"] == "org" and can_change:
            add("medium", r, "open", m["open_org"])
        if can_change and not r["justification"]:
            names = ", ".join(t.get("action", {}).get(a, a) for a in sorted(can_change))
            add("high" if can_change & DESTRUCTIVE else "medium", r, "permissions", m["permissions"].format(a=names))
        if idle is not None and idle > DORMANT_DAYS and (acts or _list(r["connections"])) \
                and not (confirmed and (today - confirmed).days <= DORMANT_DAYS):
            add("medium", r, "dormant", m["dormant"].format(n=idle))
        if r["creator_active"] == "no":
            add("medium" if r["owner"] else "high", r, "orphan", m["orphan"])
        elif not r["owner"]:
            add("medium", r, "no_owner", m["no_owner"])
        if r["approval"] == "not permitted" and idle is not None and idle <= DORMANT_DAYS:
            add("high", r, "banned", m["banned"].format(n=idle))
        elif r["approval"] == "in review" and can_change:
            add("medium", r, "unapproved", m["unapproved"].format(s=t.get("approval", {}).get("in review", "in review")))
        if r["instructions_file"]:
            text = _file(folder, r["instructions_file"], r).read_text(encoding="utf-8-sig")
            for chk, kind, n in scan_text(text):
                where = t["line"].format(n=n) if chk == "secret" else n
                add("medium" if chk == "personal" else "high", r, chk, m[chk].format(k=t["kind"].get(kind), f=r["instructions_file"], n=where))
        if r["config_file"]:
            for s in config(r, r["config_file"]):
                if s not in _list(r["connections"]):
                    add("medium", r, "undeclared", m["undeclared_server"].format(s=s, f=r["config_file"]))
    declared = {r["config_file"] for r in rows}
    for p in sorted(folder.glob("*.json")) if folder.is_dir() else []:
        if p.name not in declared:
            add("medium", None, "undeclared", m["undeclared_file"].format(f=p.name))
            config(None, p.name)
    return sorted(out, key=lambda f: SEVERITY.index(f["severity"]))


def _file(folder, name, row):
    p = inside(folder, name)
    if p is None:
        raise SystemExit(f"{row['id'] if row else name}: '{name}' is outside this client's agents/ folder. Nothing was read.")
    if not p.is_file():
        raise SystemExit(f"{row['id'] if row else name}: agents/{name} not found.")
    return p


def missing(row):
    return [f for f in MUST_ANSWER if not row[f]]


def init(ws):
    path = ws.dir / "ai_agents.csv"
    if path.exists():
        raise SystemExit(f"{path} already exists; edit it or delete it first.")
    with open(path, "w", newline="", encoding="utf-8") as f:
        safecells.writer(f).writerow(FIELDS)
    (ws.dir / "agents").mkdir(exist_ok=True)
    return ("Created ai_agents.csv (one row per agent) and agents/ (put exported instructions and MCP configuration files there).\n"
            f"audience: {', '.join(AUDIENCE)}. approval: {', '.join(APPROVAL)}. Yes/no: creator_active, reads_untrusted, private_data, human_check (a person checks before anything is sent).\n"
            f"permissions: 'crm:read; mail:send', with {', '.join(sorted(ACTIONS))}. Write 'none' for no access; leave blank only what you do not know.")


def run(ws, start=None, lang=None):
    if start == "init":
        return init(ws)
    lang = gap._lang(ws, lang)
    t, i = TEXT[lang], 4 if lang == "fr" else 3
    today = date.fromisoformat(start) if start else date.today()
    rows = load(ws)
    found = check(rows, ws.dir / "agents", today, lang)
    sev, per = Counter(f["severity"] for f in found), Counter(f["id"] for f in found)
    clean = sum(not per[r["id"]] and not missing(r) for r in rows)
    cell = lambda s: str(s).replace("|", "/") or "-"
    word = lambda kind, v: t.get(kind, {}).get(v, v)

    def access(r):
        parts = [p.rsplit(":", 1) for p in _list(r["permissions"])]
        return ", ".join(t["sep"].join([*p[:-1], word("action", p[-1].strip().lower())]) for p in parts) or (t["none"] if r["permissions"] else "?")

    md = [f"# {gap._label(ws, lang)}{t['sep']}{t['title']}", "", t["intro"].format(d=today.isoformat()), "",
          t["summary"].format(n=len(rows), f=len(found), h=sev["high"], m=sev["medium"], l=sev["low"], c=clean), "",
          f"## {t['findings']}", "", t["find_head"], "|---|---|---|---|---|---|---|"]
    md += [f"| **{t['sev'][f['severity']]}** | {f['id']} {cell(f['name'])} | {cell(f['message'])} | {CHECKS[f['check']][i]} | "
           f"{' | '.join(CHECKS[f['check']][:3])} |" for f in found]
    md += ["", f"## {t['register']}", "", t["reg_head"], "|---|---|---|---|---|---|---|---|"]
    md += [f"| {r['id']} | {cell(r['name'])} | {cell(r['owner'])} | {word('audience', r['audience']) or '?'} | {cell(access(r))} | "
           f"{word('approval', r['approval']) or '?'} | {per[r['id']]} | {len(missing(r)) or '-'} |" for r in rows]
    md += ["", t["note"]]
    sfx = gap._sfx(lang)
    (ws.output / f"agents_report{sfx}.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    with open(ws.output / f"agents_findings{sfx}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = gap._csv(f, lang)
        w.writerow(t["cols"])
        w.writerows([t["sev"][x["severity"]], x["id"], x["name"], x["check"], x["message"], CHECKS[x["check"]][i], x["owner"],
                     *CHECKS[x["check"]][:3]] for x in found)

    ask = [f"# {t['q_title']}"]
    owners = {}
    for r in rows:
        owners.setdefault(r["owner"], []).append(r)
    for owner in sorted(owners, key=lambda o: (not o, o)):
        ask += ["", f"## {owner or t['q_nobody']}", "", t["q_hello"]]
        for r in owners[owner]:
            ask += ["", f"### {r['id']} {r['name']}", "", f"- {t['q_access']}{t['sep']}{access(r)}", *(f"- {q}" for q in t["q_std"])]
            if missing(r):
                ask.append(f"- {t['q_missing']}{t['sep']}{'; '.join(t['field'][f] for f in missing(r))}.")
            ask += [f"- {t['q_fix']}{t['sep']}{f['message']}. {CHECKS[f['check']][i]}." for f in found if f["id"] == r["id"]]
    (ws.output / f"agents_owner_questions{sfx}.md").write_text("\n".join(ask) + "\n", encoding="utf-8")
    return (f"{ws.label}: {len(rows)} AI agents, {len(found)} findings ({', '.join(f'{sev[s]} {s}' for s in SEVERITY)}); language {lang}.\n"
            f"Wrote output/agents_report{sfx}.md, agents_findings{sfx}.csv and agents_owner_questions{sfx}.md (drafts, nothing sent).")
