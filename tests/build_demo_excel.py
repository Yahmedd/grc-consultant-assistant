"""Build the demo customer Excel questionnaire (fictional bank) and its answer key."""
# Run from the tests/ folder: py build_demo_excel.py
import csv
from openpyxl import Workbook
from openpyxl.styles import Font

FR = [
 ("Disposez-vous d'une politique de sécurité de l'information approuvée par la direction ?", "A.5.1"),
 ("Qui est responsable de la sécurité de l'information dans votre entreprise ?", "A.5.2"),
 ("Les accès administrateurs sont-ils protégés par une authentification multifacteur ?", "A.8.5|A.8.2"),
 ("Effectuez-vous des sauvegardes régulières et testez-vous leur restauration ?", "A.8.13"),
 ("Comment gérez-vous les vulnérabilités techniques et l'application des correctifs ?", "A.8.8"),
 ("Vos collaborateurs suivent-ils une formation de sensibilisation à la sécurité ?", "A.6.3"),
 ("Disposez-vous d'une procédure de gestion des incidents de sécurité ?", "A.5.24|A.5.26"),
 ("Les données sont-elles chiffrées au repos et en transit ?", "A.8.24"),
 ("Comment évaluez-vous la sécurité de vos propres fournisseurs ?", "A.5.19|A.5.21|A.5.22"),
 ("Les journaux d'événements sont-ils centralisés et conservés ?", "A.8.15"),
]
wb = Workbook()
s = wb.active; s.title = "Sécurité"
s["A1"] = "Questionnaire sécurité fournisseurs (banque fictive)"; s["A1"].font = Font(bold=True, size=14)
for c, h in enumerate(["N°", "Domaine", "Question", "Réponse du fournisseur", "Commentaires"], 1):
    s.cell(3, c, h).font = Font(bold=True)
for i, (q, _) in enumerate(FR, 1):
    s.cell(3 + i, 1, f"S{i:02d}"); s.cell(3 + i, 2, "Sécurité"); s.cell(3 + i, 3, q)
s.cell(4, 4, "Oui, politique PSSI v2 approuvée en 2026.")  # answer the client already wrote
en = list(csv.DictReader(open("../workspaces/velmora/questionnaires/customer_questionnaire.csv", encoding="utf-8")))
e = wb.create_sheet("Cloud")
for c, h in enumerate(["Ref", "Requirement", "Vendor response"], 1):
    e.cell(1, c, h).font = Font(bold=True)
for i, q in enumerate(en, 2):
    e.cell(i, 1, q["id"]); e.cell(i, 2, q["question"])
wb.save("../workspaces/velmora/questionnaires/bank_security_review.xlsx")
with open("../workspaces/velmora/questionnaires/bank_security_review_key.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["sheet", "row", "expected_control"])
    w.writerows([("Sécurité", 3 + i, x) for i, (_, x) in enumerate(FR, 1)])
    w.writerows([("Cloud", i, q["expected_control"]) for i, q in enumerate(en, 2)])
print("built")
