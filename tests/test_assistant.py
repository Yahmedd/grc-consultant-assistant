"""Fast checks that run at every change, without any AI model: python -m pytest tests

They cover the promises made in the README: no answer without evidence, client data stays local,
the original files are never modified, and the demo figures are the real ones.
The accuracy of the matching itself is measured separately, in tests/trust/.
"""
import csv
import json
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import assistant  # noqa: E402
from grc_assistant import audit_ready, excel, policy, questionnaire, workflow, workspace  # noqa: E402

DAY = "2026-12-18"


@pytest.fixture
def clients(tmp_path, monkeypatch):
    """A throwaway copy of the two demo clients, so no test touches the published files."""
    shutil.copytree(ROOT / "workspaces", tmp_path / "ws", ignore=shutil.ignore_patterns("chroma_db", "_feeds"))
    monkeypatch.setattr(workspace, "WORKSPACES", tmp_path / "ws")
    return lambda slug: workspace.Workspace(slug)


def doc(control="A.8.13 Backups", status="Implemented", evidence="Daily encrypted backups"):
    return f"Control: ISO/IEC 27001:2022 {control}\nCustomers ask about: x\nStatus: {status}\nEvidence: {evidence}\nOwner: IT Lead\nLast reviewed: 2026-01-01"


# ---- answers come from evidence only
def test_says_no_evidence_instead_of_answering():
    d = questionnaire._draft("Do you run a bug bounty?", [(doc(), 0.40), (doc("A.8.8 Patching"), 0.30)], 0.65)
    assert d["verdict"] == "No evidence" and d["needs_review"] == "yes"
    assert "Daily encrypted backups" not in d["answer"] and not d["answer"].startswith("Yes")


def test_no_evidence_in_french_never_says_yes():
    d = questionnaire._draft("Avez-vous un bug bounty ?", [(doc(), 0.40)], 0.535)
    text = excel._wording(d, True)
    assert text.startswith("Aucune preuve") and "Oui" not in text


def test_good_match_is_ready():
    d = questionnaire._draft("Do you make backups?", [(doc(), 0.80), (doc("A.8.8 Patching"), 0.50)], 0.65)
    assert (d["verdict"], d["needs_review"]) == ("Yes", "no")


@pytest.mark.parametrize("hits,question,limit,reason", [
    ([(doc(), 0.80), (doc("A.8.14 Redundancy"), 0.79)], "Do you make backups?", 0.65, "close call"),
    ([(doc(status="Missing"), 0.80)], "Do you make backups?", 0.65, "control is missing"),
    ([(doc(evidence="Backup policy"), 0.80)], "How often do you make backups?", 0.65, "asks for a time"),
    ([(doc(evidence="Backup policy"), 0.80)], "À quelle fréquence faites-vous des sauvegardes ?", 0.535, "asks for a time"),
    ([(doc(), 0.99)], "Do you make backups?", None, "no evidence limit"),
])
def test_doubtful_answers_go_to_a_human(hits, question, limit, reason):
    d = questionnaire._draft(question, hits, limit)
    assert d["needs_review"] == "yes" and reason in d["review_reason"]


def test_every_default_model_has_a_limit():
    assert {"BAAI/bge-base-en-v1.5", "ollama:bge-m3", questionnaire.MODEL_FR_FALLBACK} <= set(questionnaire.MIN_SCORE)


def test_owner_and_dates_do_not_influence_matching():
    t = questionnaire.index_text(doc())
    assert "Daily encrypted backups" in t and "IT Lead" not in t and "2026" not in t


# ---- the customer's Excel file
def test_fill_keeps_original_and_existing_answers(clients, monkeypatch):
    from openpyxl import load_workbook
    ws = clients("velmora")
    src = ws.dir / "questionnaires" / "bank_security_review.xlsx"
    before = src.read_bytes()
    monkeypatch.setattr(questionnaire, "french_model", lambda: "ollama:bge-m3")
    monkeypatch.setattr(questionnaire, "draft_all", lambda w, qs, m: [questionnaire._draft(q, [(doc(), 0.1)], 0.65) for q in qs])
    excel.fill(ws, "bank_security_review.xlsx")
    assert src.read_bytes() == before
    sheet = load_workbook(ws.output / "bank_security_review_filled.xlsx")["Sécurité"]
    assert sheet.cell(4, 4).value == "Oui, politique PSSI v2 approuvée en 2026."
    assert sheet.cell(5, 4).value.startswith("Aucune preuve") and sheet.cell(5, 4).fill.fgColor.rgb.endswith(excel.YELLOW)


# ---- client data stays on the machine
def test_local_model_address_is_this_machine_only():
    assert questionnaire.OLLAMA == "http://127.0.0.1:11434"
    urls = re.findall(r"https?://[^\"'/ ]+", (ROOT / "grc_assistant" / "policy.py").read_text(encoding="utf-8"))
    assert set(urls) <= {"http://127.0.0.1:11434"}


def test_only_the_two_fictional_clients_are_published():
    def git(*a):
        return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    if git("rev-parse", "--git-dir").returncode:
        pytest.skip("not a git checkout")
    assert {p.split("/")[1] for p in git("ls-files", "workspaces").stdout.split()} == {"velmora", "brightlane"}
    assert git("check-ignore", "workspaces/real_client/profile.json").returncode == 0


def test_ollama_off_uses_the_fallback(monkeypatch):
    def off(*a, **k):
        raise OSError("refused")
    monkeypatch.setattr(urllib.request, "urlopen", off)
    assert questionnaire.french_model() == questionnaire.MODEL_FR_FALLBACK


@pytest.mark.parametrize("reply", [{"response": "", "done_reason": "stop"}, {"response": "half a pol", "done_reason": "length"}])
def test_bad_model_output_is_never_saved(clients, monkeypatch, reply):
    class R:
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self): return json.dumps(reply).encode()
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: R())
    ws = clients("velmora")
    for f in (ws.output / "policies").glob("*_polished.md"):
        f.unlink()
    assert "skipped" in policy.run(ws, "security", "en", "--polish")
    assert not list((ws.output / "policies").glob("*_polished.md"))


# ---- EBIOS RM and the audit check
def test_ebios_patch_deadline_follows_the_scan(clients):
    from grc_assistant import ebios
    ws = clients("velmora")
    ebios.run(ws, DAY, "en")
    row = next(x for x in (ws.output / "ebios" / "05_risk_treatment.md").read_text(encoding="utf-8").splitlines() if "| Patch internet-facing" in x)
    assert "2026-12-21" in row  # 3 days after the scan, not 90
    s = json.loads((ws.dir / "checks" / "ebios_summary.json").read_text(encoding="utf-8"))
    assert len(s["risks"]) == 4 and all(r["g2"] <= r["g"] and r["v2"] <= r["v"] for r in s["risks"])


def test_audit_check_accepts_documents_written_only_in_french(clients):
    from grc_assistant import ebios
    ws = clients("brightlane")
    shutil.rmtree(ws.output)
    ws.output.mkdir()
    ebios.run(ws, DAY, "fr")
    with open(ws.dir / "isms_records.csv", "a", encoding="utf-8") as f:
        f.write(f"approval,{DAY},EBIOS-05,CEO,test\n")
    risk = [c for c in audit_ready.check(ws, DAY, "fr")["checks"] if c["ref"] in ("6.1.2", "6.1.3, 8.2, 8.3")]
    assert len(risk) == 2 and all(c["ok"] for c in risk)


def test_next_steps_offer_ebios_to_french_clients(clients):
    ws = clients("velmora")
    state = lambda: next(s["state"] for s in workflow.status(ws) if s["id"] == "ebios")
    assert state() == "done"
    shutil.rmtree(ws.output / "ebios")
    assert state() in ("open", "next", "todo")
    p = ws.dir / "profile.json"
    prof = json.loads(p.read_text(encoding="utf-8"))
    prof["answers"]["country"] = "uk"
    p.write_text(json.dumps(prof), encoding="utf-8")
    assert state() == "skip"


# ---- every offline command runs on both demo clients, in both languages
@pytest.mark.parametrize("slug", ["velmora", "brightlane"])
@pytest.mark.parametrize("cmd", ["next", "proposal", "evidence", "calendar", "policy all", "isms", "continuity", "ebios", "audit", "ciso", "dashboard"])
def test_command_runs(clients, capsys, slug, cmd):
    name, *rest = cmd.split()
    dated = [DAY] if name in ("evidence", "isms", "ebios", "ciso", "dashboard") else []
    for lang in ("--en", "--fr"):
        if name in ("next",) and lang == "--en":
            lang = None
        assistant.main([name, slug, *rest, *dated, *([lang] if lang else [])])
    assert capsys.readouterr().out.strip()


def test_dashboard_is_one_offline_file(clients):
    ws = clients("velmora")
    assistant.main(["dashboard", "velmora", DAY])
    page = (ws.output / "dashboard.html").read_text(encoding="utf-8")
    assert '"ebios": {' in page
    assert not re.search(r"<(script|link|img)[^>]+(src|href)=[\"']https?://", page)


# ---- the figures quoted in the README
def test_readme_gap_figure(clients, capsys):
    assistant.main(["gap", "brightlane", "2027-01-15"])
    assert "31.1" in (clients("brightlane").output / "gap_report.md").read_text(encoding="utf-8")


# ---- the trust test itself
@pytest.mark.parametrize("lang", ["en", "fr"])
def test_question_set_is_balanced(lang):
    with open(ROOT / "tests" / "trust" / f"questions_{lang}.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    known = set(questionnaire.control_set())
    assert len(rows) == len({r["question"] for r in rows}) == 60
    for split in ("tuning", "held-out"):
        part = [r for r in rows if r["split"] == split]
        assert len(part) == 30 and sum(r["expected_control"] == "none" for r in part) == 10
    assert all(c in known for r in rows if r["expected_control"] != "none" for c in r["expected_control"].split("|"))
