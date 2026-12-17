"""Render the GRC consultant assistant demo video from real outputs (Pillow + ffmpeg via imageio)."""
# Usage: py make_demo_video.py <repo dir> <dir with out_fill.txt, out_gap.txt, out_ai.txt> <output.mp4>
import csv
import sys
from pathlib import Path

import imageio.v2 as imageio
import numpy as np
from openpyxl import load_workbook
from PIL import Image, ImageDraw, ImageFont

REPO = Path(sys.argv[1])
SP = Path(sys.argv[2])
OUT = Path(sys.argv[3])
W, H, FPS = 1280, 720, 15
F = "C:/Windows/Fonts/"
MONO = ImageFont.truetype(F + "consola.ttf", 20)
MONO_S = ImageFont.truetype(F + "consola.ttf", 17)
SANS = ImageFont.truetype(F + "arial.ttf", 22)
SANS_S = ImageFont.truetype(F + "arial.ttf", 17)
BOLD = ImageFont.truetype(F + "arialbd.ttf", 26)
TITLE = ImageFont.truetype(F + "arialbd.ttf", 48)
BG, FG, DIM, ACC = (16, 20, 28), (230, 233, 238), (140, 148, 160), (255, 153, 51)
GREEN, YELLOW, RED, BLUE = (198, 239, 206), (255, 235, 156), (255, 199, 206), (189, 215, 238)

frames = []


def hold(img, sec):
    arr = np.asarray(img)
    frames.extend([arr] * int(sec * FPS))


def canvas():
    return Image.new("RGB", (W, H), BG)


def caption(d, text, y=H - 60):
    tw = d.textlength(text, font=SANS)
    d.rounded_rectangle([(W - tw) / 2 - 18, y - 10, (W + tw) / 2 + 18, y + 34], 10, fill=(40, 46, 58))
    d.text(((W - tw) / 2, y), text, font=SANS, fill=FG)


def card(lines, sec, sub=None):
    img = canvas()
    d = ImageDraw.Draw(img)
    y = H / 2 - 40 * len(lines)
    for i, (txt, font, col) in enumerate(lines):
        tw = d.textlength(txt, font=font)
        d.text(((W - tw) / 2, y), txt, font=font, fill=col)
        y += 70 if font is TITLE else 44
    if sub:
        caption(d, sub)
    hold(img, sec)


def terminal(cmd, output, title, sec_after=4.0, note=None):
    """Type the command, then show the output."""
    def base():
        img = canvas()
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([40, 70, W - 40, H - 90], 14, fill=(10, 12, 18), outline=(60, 66, 80))
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            d.ellipse([60 + i * 24, 88, 74 + i * 24, 102], fill=c)
        d.text((W / 2 - d.textlength(title, font=SANS_S) / 2, 84), title, font=SANS_S, fill=DIM)
        return img, d
    prompt = "> "
    for k in range(0, len(cmd) + 1, 2):
        img, d = base()
        d.text((70, 130), prompt + cmd[:k] + "_", font=MONO, fill=ACC)
        frames.append(np.asarray(img))
    img, d = base()
    d.text((70, 130), prompt + cmd, font=MONO, fill=ACC)
    hold(img, 0.6)
    y = 170
    for line in output:
        d.text((70, y), line, font=MONO_S, fill=FG)
        y += 26
        hold(img, 0.25)
    if note:
        caption(d, note)
    hold(img, sec_after)


def table(title, head, rows, colors, widths, note, sec):
    img = canvas()
    d = ImageDraw.Draw(img)
    d.text((40, 28), title, font=BOLD, fill=FG)
    x0, y, rh = 40, 80, 40
    xs = [x0]
    for w in widths:
        xs.append(xs[-1] + w)
    for i, h in enumerate(head):
        d.rectangle([xs[i], y, xs[i + 1], y + rh], fill=(52, 60, 76))
        d.text((xs[i] + 8, y + 9), h, font=SANS_S, fill=FG)
    y += rh
    for r, row in enumerate(rows):
        for i, cell in enumerate(row):
            fill = colors[r].get(i, (250, 250, 250))
            d.rectangle([xs[i], y, xs[i + 1], y + rh], fill=fill, outline=(200, 204, 212))
            text = str(cell)
            while d.textlength(text, font=SANS_S) > widths[i] - 14 and len(text) > 3:
                text = text[:-4] + "..."
            d.text((xs[i] + 8, y + 10), text, font=SANS_S, fill=(20, 24, 32))
        y += rh
    caption(d, note)
    hold(img, sec)


# 1. title and problem
card([("GRC consultant assistant", TITLE, FG),
      ("AI drafts. I check every line. Client data stays on my machine.", SANS, ACC),
      ("Ahmed Mejbri, GRC & security engineer", SANS_S, DIM)], 4.5)
card([("A bank sends a security questionnaire in Excel:", BOLD, FG),
      ("30 questions, one sheet in French, one in English.", SANS, FG),
      ("Usually: days of copy-paste from policies and evidence.", SANS, DIM)], 4)

# 2. fill
fill_out = [l.replace(str(REPO) + "\\", "").replace("C:\\Users\\midou\\Desktop\\Job Search\\portfolio\\grc-consultant-assistant\\", "")
            for l in (SP / "out_fill.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
terminal("py assistant.py fill velmora bank_security_review.xlsx", fill_out, "Velmora Payments (fictional client)",
         note="Runs offline: local embeddings, one private folder per client")

wb = load_workbook(REPO / "workspaces/velmora/output/bank_security_review_filled.xlsx")
s = wb["Cloud"]
head_cells = [c.value for c in s[1]]
ci = {h: i + 1 for i, h in enumerate(head_cells)}
rows, colors = [], []
for r in range(2, 12):
    ans = s.cell(r, ci["Vendor response"])
    rows.append([s.cell(r, 1).value, s.cell(r, 2).value, ans.value, s.cell(r, ci["Assistant: ISO 27001 control"]).value,
                 s.cell(r, ci["Assistant: to check before sending"]).value])
    rgb = (ans.fill.fgColor.rgb or "")[-6:]
    colors.append({2: GREEN if rgb == "C6EFCE" else YELLOW})
table("The client's own file, filled on a copy (English sheet, first 10 rows)",
      ["Ref", "Question", "Draft answer", "ISO 27001 control", "To check"], rows, colors,
      [60, 330, 330, 230, 250], "Green = ready.  Yellow = I check it before sending.  The original file is untouched.", 8)

s = wb["Sécurité"]
rows, colors = [], []
for r in range(4, 10):
    rows.append([s.cell(r, 1).value, s.cell(r, 3).value, s.cell(r, 4).value, s.cell(r, 6).value])
    colors.append({2: YELLOW})
table("French sheet: matched with a multilingual model",
      ["N°", "Question", "Réponse du fournisseur", "Contrôle"], rows, colors, [60, 420, 520, 200],
      "Answers the client already wrote are kept, never overwritten.", 6)

card([("Tested on a scored questionnaire", BOLD, FG),
      ("19/20 correct controls in English, 8/10 in French", SANS, ACC),
      ("Every miss is flagged for review, and written in the README", SANS, DIM)], 4)

# 3. gap analysis
gap_out = [l for l in (SP / "out_gap.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
terminal("py assistant.py gap brightlane 2027-01-15 --fr", gap_out, "Brightlane AI (fictional 30-person AI startup)",
         sec_after=2.5, note="ISO 27001 gap analysis: 118 requirements, my own method, French or English")
rep = (REPO / "workspaces/brightlane/output/gap_report_fr.md").read_text(encoding="utf-8").splitlines()
theme_rows = [l.strip("|").split("|") for l in rep if l.startswith("| Clauses") or l.startswith("| A.")][:5]
rows = [[c.strip() for c in r[:4]] for r in theme_rows]
table("Rapport d'écarts ISO 27001 (extrait)", ["Thème", "Exigences", "Maturité", "Non commencé"], rows,
      [{} for _ in rows], [380, 180, 180, 200],
      "Plus: 13 documents exigés, plan d'action daté P1 à P4, projet de déclaration d'applicabilité", 6)

# 4. AI Act
ai_out = [l for l in (SP / "out_ai.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
terminal("py assistant.py ai brightlane 2027-01-15", ai_out, "Brightlane AI (fictional)", sec_after=2,
         note="EU AI Act screening + ISO 42001, dates as amended in July 2026")
rep = (REPO / "workspaces/brightlane/output/ai_report.md").read_text(encoding="utf-8").splitlines()
sys_rows = [[c.strip().replace("**", "") for c in l.strip("|").split("|")] for l in rep if l.startswith("| AI-")]
rows = [[r[0], r[1], r[2], r[3], r[5]] for r in sys_rows]
COL = {"Prohibited": RED, "High-risk": YELLOW, "Transparency duties": BLUE, "Minimal risk": GREEN}
colors = [{3: COL.get(r[3], (250, 250, 250))} for r in rows]
table("AI Act category per system", ["ID", "System", "Role", "Category", "Deadline"], rows, colors,
      [80, 300, 260, 300, 200], "Each obligation is linked to the ISO 42001 work that proves it", 7)

# 5. end
card([("AI-augmented GRC consulting", TITLE, FG),
      ("Questionnaires, ISO 27001 readiness, AI Act + ISO 42001", SANS, ACC),
      ("github.com/Yahmedd/grc-consultant-assistant", SANS, FG),
      ("ahmedmejbri.me", SANS, DIM)], 5)

imageio.mimsave(OUT, frames, fps=FPS, codec="libx264", quality=8, macro_block_size=16)
print(f"{OUT} {len(frames) / FPS:.1f}s")
