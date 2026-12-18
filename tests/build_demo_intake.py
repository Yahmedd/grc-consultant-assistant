"""Fill the scoping questionnaire (intake.xlsx) for the two fictional demo clients, and seed their earlier
report snapshots so the dashboard can show progress over time. Fictional data only.

Run from anywhere: py tests/build_demo_intake.py
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from openpyxl import load_workbook  # noqa: E402

from grc_assistant import intake, workspace  # noqa: E402

DEMO = {
    "velmora": {
        "name": "Velmora Payments", "country": "France", "eu_customers": "Yes", "sector": "Payment or e-money institution",
        "employees": "50 to 249", "turnover": "10 to 50 M€", "languages": "French, English", "report_lang": "English",
        "personal_data": "Yes", "health_hosting": "No", "card_data": "Yes", "digital_products": "No",
        "ai": "Staff use AI tools from vendors", "fin_clients": "No", "public_cloud": "No", "oiv": "No",
        "us_soc2": "Yes", "customer_iso": "Yes", "goal": "ISO 27001 certification", "target_date": "2027-06",
        "driver": "Our partner bank requires ISO 27001 before renewing the contract", "security_lead": "Yes",
        "certifications": "None", "hosting": "AWS (Paris region), OVHcloud", "incident": "No",
        "key_suppliers": "Nimbus Hosting, Clarivo HR, Sendora",
    },
    "brightlane": {
        "name": "Brightlane AI", "country": "France", "eu_customers": "Yes", "sector": "Software or SaaS",
        "employees": "10 to 49", "turnover": "Under 10 M€", "languages": "English, French", "report_lang": "English",
        "personal_data": "Yes", "health_hosting": "No", "card_data": "No", "digital_products": "No",
        "ai": "We build or train our own models", "fin_clients": "No", "public_cloud": "No", "oiv": "No",
        "us_soc2": "No", "customer_iso": "Yes", "goal": "ISO 27001 certification", "target_date": "2027-09",
        "driver": "Enterprise customers ask for ISO 27001 and proof that our AI is governed", "security_lead": "No",
        "certifications": "None", "hosting": "Google Cloud (Belgium region)", "incident": "No", "key_suppliers": "",
    },
}
# earlier fictional report snapshots: date, ISO 27001 %, ISO 42001 %, P1 actions, actions
HISTORY = {
    "velmora": [("2026-07-15", 48.0, "", 9, 31), ("2026-10-15", 74.8, "", 3, 14)],
    "brightlane": [("2026-10-15", 12.4, 6.1, 68, 181), ("2026-12-01", 22.7, 15.0, 61, 177)],
}

for slug, answers in DEMO.items():
    ws = workspace.Workspace(slug)
    intake.init(ws, "en", force=True)
    path = ws.dir / "intake.xlsx"
    wb = load_workbook(path)
    s = wb["Questionnaire"]
    for row in s.iter_rows(min_row=5):
        qid = row[0].value
        if qid in answers and answers[qid]:
            row[3].value = answers[qid]
    wb.save(path)
    print(intake.run(ws))
    hist = ws.dir / "history.csv"
    keep = [r for r in csv.DictReader(open(hist, encoding="utf-8"))] if hist.exists() else []
    seeded = {d for d, *_ in HISTORY[slug]}
    rows = [{"date": d, "iso27001": i, "iso42001": a, "p1": p, "actions": n} for d, i, a, p, n in HISTORY[slug]]
    rows += [r for r in keep if r["date"] not in seeded]
    with open(hist, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["date", "iso27001", "iso42001", "p1", "actions"])
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: r["date"]))
