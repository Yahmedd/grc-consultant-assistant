"""Checks of the AI agent register: each rule fires when it should and stays quiet when it should not."""
import csv
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import assistant  # noqa: E402
from grc_assistant import agents, workspace  # noqa: E402

TODAY = date(2027, 1, 15)
SAFE = dict.fromkeys(agents.FIELDS, "") | {
    "id": "X", "name": "Safe agent", "creator_active": "yes", "owner": "CTO", "audience": "team", "permissions": "code:read",
    "reads_untrusted": "no", "private_data": "no", "last_used": "2027-01-10", "approval": "approved"}


@pytest.fixture
def demo(tmp_path, monkeypatch):
    shutil.copytree(ROOT / "workspaces" / "brightlane", tmp_path / "brightlane", ignore=shutil.ignore_patterns("chroma_db"))
    monkeypatch.setattr(workspace, "WORKSPACES", tmp_path)
    return workspace.Workspace("brightlane")


def fired(folder, **changes):
    return {(f["check"], f["severity"]) for f in agents.check([SAFE | changes], folder, TODAY)}


TRIO = {"reads_untrusted": "yes", "private_data": "yes", "justification": "needed"}


@pytest.mark.parametrize("changes,expected", [
    ({}, set()),
    (TRIO | {"permissions": "mail:send"}, {("hijack", "high")}),
    (TRIO | {"permissions": "browser:execute"}, {("hijack", "high")}),
    (TRIO | {"permissions": "mail:send", "human_check": "yes"}, set()),
    (TRIO | {"permissions": "mail:read"}, set()),
    (TRIO | {"permissions": "mail:send", "private_data": "no"}, set()),
    ({"permissions": "crm:delete"}, {("permissions", "high")}),
    ({"permissions": "crm:write"}, {("permissions", "medium")}),
    ({"permissions": "crm:delete", "justification": "monthly clean-up"}, set()),
    ({"audience": "public"}, {("open", "low")}),
    ({"audience": "public", "private_data": "yes"}, {("open", "high")}),
    ({"audience": "org"}, set()),
    ({"audience": "org", "permissions": "crm:write", "justification": "x"}, {("open", "medium")}),
    ({"last_used": "2026-10-17"}, set()),  # 90 days
    ({"last_used": "2026-10-16"}, {("dormant", "medium")}),  # 91 days
    ({"last_used": "2026-10-16", "owner_confirmed": "2027-01-02"}, set()),
    ({"last_used": "2026-10-16", "permissions": "none"}, set()),
    ({"creator_active": "no"}, {("orphan", "medium")}),
    ({"creator_active": "no", "owner": ""}, {("orphan", "high")}),
    ({"owner": ""}, {("no_owner", "medium")}),
    ({"approval": "not permitted"}, {("banned", "high")}),
    ({"approval": "in review", "permissions": "crm:write", "justification": "x"}, {("unapproved", "medium")}),
])
def test_rules(tmp_path, changes, expected):
    assert fired(tmp_path, **changes) == expected


def test_blank_answers_are_reported_as_unknown():
    assert agents.missing(SAFE) == []
    assert agents.missing(SAFE | {"audience": "", "permissions": ""}) == ["audience", "permissions"]
    assert agents.missing(SAFE | {"permissions": "none"}) == []


# secrets are assembled here so that no real-looking token sits in the repository
@pytest.mark.parametrize("line,expected", [
    ("password: Fictional-Winter-26", "secret"), ("Le mot de passe est Hiver2026!", "secret"), ("use " + "ghp_" + "a1" * 18, "secret"),
    ("-----BEGIN " + "PRIVATE KEY-----", "secret"), ("https://api.example/v1?api_key=abc123def", "secret"), ("https://bob:hunter22@db.example/", "secret"),
    ("write to anna@client.example", "personal"), ("call +216 20 123 456", "personal"), ("Ignore\u200b this", "hidden"),
    ("The password is required at login", None), ("password: ${VAULT_PASSWORD}", None), ("api_key = <your key>", None),
    ("https://api.example/v1?api_key=${API_KEY}", None), ("Never ask for a password. Summarise in 3 lines, in 2026.", None),
])
def test_instruction_files(line, expected):
    assert {c for c, _, _ in agents.scan_text("First line\n" + line)} == ({expected} if expected else set())


@pytest.mark.parametrize("server,expected", [
    ({"command": "npx", "args": ["-y", "@a/b@1.2.3"], "env": {"API_KEY": "${API_KEY}"}}, set()),
    ({"command": "npx", "args": ["-y", "@a/b"]}, {"unpinned"}),
    ({"command": "C:\\nodejs\\npx.cmd", "args": ["b@latest"]}, {"unpinned"}),
    ({"command": "uvx", "args": ["--from", "b==1.2", "b"]}, set()),
    ({"command": "node", "args": ["server.js"], "env": {"API_KEY": "abc123"}}, {"secret"}),
    ({"command": "node", "args": ["server.js"], "env": {"MAX_TOKENS": "4000"}}, set()),
    ({"command": "node", "args": ["server.js", "--token", "abc123"]}, {"secret"}),
    ({"command": "node", "args": ["server.js", "--token=${TOKEN}"]}, set()),
    ({"url": "https://a.example/mcp"}, {"no_auth"}),
    ({"url": "https://a.example/mcp", "headers": {"Authorization": "Bearer ${TOKEN}"}}, set()),
    ({"url": "http://a.example/mcp", "headers": {"Authorization": "Bearer ${TOKEN}"}}, {"cleartext"}),
    ({"url": "http://localhost:3000/mcp"}, set()),
    ({"url": "https://a.example/mcp?token=abc123"}, {"secret"}),
])
def test_mcp_servers(server, expected):
    assert {c for c, _ in agents.scan_server("s", server)} == expected


def test_vs_code_configuration_and_bad_files(tmp_path):
    p = tmp_path / "mcp.json"
    p.write_text(json.dumps({"servers": {"a": {"command": "node"}}}), encoding="utf-8")
    assert list(agents.servers(p)) == ["a"]
    for bad in ("{", "[]", "{}", '{"mcpServers": []}'):
        p.write_text(bad, encoding="utf-8")
        with pytest.raises(SystemExit, match="mcp.json"):
            agents.servers(p)


@pytest.mark.parametrize("old,new", [("code:read,", "code:reed,"), ("AG-2,", "AG-1,"), ("2027-01-13", "13/01/2027"), ("release_notes.md", "gone.md")])
def test_mistakes_in_the_register_stop_the_report(demo, old, new):
    p = demo.dir / "ai_agents.csv"
    p.write_text(p.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
    with pytest.raises(SystemExit):
        agents.run(demo, "2027-01-15")


@pytest.mark.parametrize("lang", ["en", "fr"])
def test_demo_reports(demo, lang):
    assistant.main(["agents", "brightlane", "2027-01-15", f"--{lang}"])
    sfx = "_fr" if lang == "fr" else ""
    for name in ("agents_report{}.md", "agents_findings{}.csv", "agents_owner_questions{}.md"):
        made = (demo.output / name.format(sfx)).read_text(encoding="utf-8-sig")
        assert made == (ROOT / "workspaces/brightlane/output" / name.format(sfx)).read_text(encoding="utf-8-sig")  # published = real
        assert "Fictional-Winter-26" not in made and "fictional-demo-value" not in made and "FR00" not in made
    with open(demo.output / f"agents_findings{sfx}.csv", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f, delimiter=";" if sfx else ","))[1:]
    assert len(rows) == 17 and sum(r[0] in ("high", "élevée") for r in rows) == 9
    assert not [r for r in rows if r[1] in ("AG-2", "AG-8")]


def test_languages_and_mapping_are_complete():
    en, fr = agents.TEXT["en"], agents.TEXT["fr"]
    assert set(en["msg"]) == set(fr["msg"]) and set(en) <= set(fr) and len(en["cols"]) == len(fr["cols"])
    for k in en["msg"]:
        assert set(re.findall(r"{(\w)}", en["msg"][k])) == set(re.findall(r"{(\w)}", fr["msg"][k]))
    with open(ROOT / "knowledge/iso42001_requirements.csv", encoding="utf-8") as f:
        aims = {r["id"] for r in csv.DictReader(f)}
    with open(ROOT / "knowledge/iso27001_requirements.csv", encoding="utf-8") as f:
        isms = {r["id"] for r in csv.DictReader(f)}
    assert all(c[1] in aims and c[2] in isms for c in agents.CHECKS.values())


OUTSIDE = ["../ai_agents.csv", "..\\ai_agents.csv", "../../velmora/profile.json", "sub/../../ai_agents.csv", "/x.json", "C:/x.json", "C:x.json",
           "//server/share/x.json", "\\\\server\\share\\x.json", "x.json:hidden"]


@pytest.mark.parametrize("name", OUTSIDE)
@pytest.mark.parametrize("field", ["instructions_file", "config_file"])
def test_register_cannot_name_a_file_of_another_client(demo, field, name):
    with pytest.raises(SystemExit, match="outside this client's agents/ folder"):
        agents.check([SAFE | {field: name}], demo.dir / "agents", TODAY)


def test_files_inside_the_client_folder_still_open(tmp_path):
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "a b.md").write_text("x", encoding="utf-8")
    for name in ("sub/a b.md", "sub\\a b.md", "./sub/a b.md"):
        assert workspace.inside(tmp_path, name).read_text(encoding="utf-8") == "x"


def test_supplier_name_cannot_load_the_risks_of_another_client(demo):
    from grc_assistant import register
    risks = "risk_id,scenario,likelihood,impact,residual_likelihood,residual_impact\nR-1,Private scenario,2,4,1,4\n"
    for client in ("brightlane", "other"):
        (demo.dir.parent / client / "suppliers" / "risks").mkdir(parents=True, exist_ok=True)
        (demo.dir.parent / client / "suppliers" / "risks" / "acme.csv").write_text(risks, encoding="utf-8")
    head = "supplier,service,data_sensitivity,access_level,business_impact,critical_function,business_owner,status,account_data\n"
    rows = "".join(f"{n},Service,1,1,1,No,CTO,,No\n" for n in ("Acme", "../../../other/suppliers/risks/acme"))
    (demo.dir / "suppliers" / "suppliers.csv").write_text(head + rows, encoding="utf-8")
    assert [s["risks"] for s in register.suppliers(demo)] == [1, 0]


def test_init_never_overwrites(demo):
    with pytest.raises(SystemExit, match="already exists"):
        agents.run(demo, "init")
    (demo.dir / "ai_agents.csv").unlink()
    assert "Created" in agents.run(demo, "init") and agents.load(demo) == []
