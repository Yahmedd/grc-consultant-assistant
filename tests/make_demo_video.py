"""Render the narrated demo video from real command output (Pillow + ffmpeg via imageio-ffmpeg).

Usage: py make_demo_video.py <repo dir> <dir with out_fill.txt, out_gap.txt, out_ai.txt> <voice dir> <en|fr> <output.mp4>
The voice dir holds one narration clip per scene: <lang>_01.mp3 ... <lang>_11.mp3 (edge-tts, see README).
Each scene lasts as long as its narration plus a short pause, with a minimum length.
"""
import re
import subprocess
import sys
from pathlib import Path

import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from openpyxl import load_workbook
from PIL import Image, ImageDraw, ImageFont

REPO, SP, VO, LANG, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], Path(sys.argv[5])
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
W, H, FPS = 1280, 720, 15
F = "C:/Windows/Fonts/"
MONO, MONO_S = ImageFont.truetype(F + "consola.ttf", 20), ImageFont.truetype(F + "consola.ttf", 17)
SANS, SANS_S = ImageFont.truetype(F + "arial.ttf", 22), ImageFont.truetype(F + "arial.ttf", 17)
BOLD, TITLE = ImageFont.truetype(F + "arialbd.ttf", 26), ImageFont.truetype(F + "arialbd.ttf", 48)
BG, FG, DIM, ACC = (16, 20, 28), (230, 233, 238), (140, 148, 160), (255, 153, 51)
GREEN, YELLOW, RED, BLUE = (198, 239, 206), (255, 235, 156), (255, 199, 206), (189, 215, 238)

T = {
    "en": {
        "sub": "AI drafts. I check every line. Client data stays on my machine.",
        "me": "Ahmed Mejbri, GRC & security engineer",
        "p1": "A bank sends a security questionnaire in Excel:", "p2": "30 questions, one sheet in French, one in English.",
        "p3": "By hand: days of copy-paste from policies and evidence.",
        "c_fill": "Runs offline: local embeddings, one private folder per client",
        "t_en": "The client's own file, filled on a copy (English sheet, first 10 rows)",
        "h_en": ["Ref", "Question", "Draft answer", "ISO 27001 control", "To check"],
        "c_en": "Green = ready.  Yellow = I check it before sending.  The original file is untouched.",
        "t_fr": "French sheet: matched with a multilingual model", "c_fr": "Answers the client already wrote are kept, never overwritten.",
        "s1": "Tested on a scored questionnaire", "s2": "19/20 correct controls in English, 8/10 in French",
        "s3": "Every miss is flagged for review, and written in the README",
        "c_gap": "ISO 27001 gap analysis: 118 requirements, my own method, French or English",
        "c_gap2": "Plus: 13 required documents, dated action plan P1 to P4, draft Statement of Applicability",
        "c_ai": "EU AI Act screening + ISO 42001, dates as amended in July 2026",
        "t_ai": "AI Act category per system", "h_ai": ["ID", "System", "Role", "Category", "Deadline"],
        "c_ai2": "Each obligation is linked to the ISO 42001 work that proves it",
        "e1": "AI-augmented GRC consulting", "e2": "Questionnaires, ISO 27001 readiness, AI Act + ISO 42001",
        "ai_report": "ai_report.md", "cat_col": 3,
    },
    "fr": {
        "sub": "L'IA prépare. Je vérifie chaque ligne. Les données client restent sur ma machine.",
        "me": "Ahmed Mejbri, ingénieur GRC et sécurité",
        "p1": "Une banque envoie un questionnaire de sécurité sur Excel :", "p2": "30 questions, une feuille en français, une en anglais.",
        "p3": "À la main : des jours de copier-coller depuis les politiques et les preuves.",
        "c_fill": "Hors ligne : modèles locaux, un dossier privé par client",
        "t_en": "Le fichier du client, rempli sur une copie (feuille anglaise, 10 premières lignes)",
        "h_en": ["Réf.", "Question", "Réponse proposée", "Mesure ISO 27001", "À vérifier"],
        "c_en": "Vert = prêt.  Jaune = je vérifie avant l'envoi.  Le fichier d'origine n'est pas modifié.",
        "t_fr": "Feuille en français : modèle multilingue", "c_fr": "Les réponses déjà écrites par le client sont gardées.",
        "s1": "Testé sur un questionnaire noté", "s2": "Bonne mesure 19 fois sur 20 en anglais, 8 sur 10 en français",
        "s3": "Chaque erreur est signalée pour vérification, et décrite dans le README",
        "c_gap": "Analyse d'écarts ISO 27001 : 118 exigences, ma propre méthode, en français ou en anglais",
        "c_gap2": "En plus : 13 documents exigés, plan d'action daté P1 à P4, projet de DdA",
        "c_ai": "Analyse AI Act + ISO 42001, dates modifiées en juillet 2026",
        "t_ai": "Catégorie AI Act par système", "h_ai": ["ID", "Système", "Rôle", "Catégorie", "Échéance"],
        "c_ai2": "Chaque obligation renvoie au travail ISO 42001 qui la prouve",
        "e1": "Conseil GRC augmenté par l'IA", "e2": "Questionnaires, préparation ISO 27001, AI Act + ISO 42001",
        "ai_report": "ai_report_fr.md", "cat_col": 3,
    },
}[LANG]


def duration(mp3):
    err = subprocess.run([FFMPEG, "-i", str(mp3)], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


CLIPS = [VO / f"{LANG}_{i:02d}.mp3" for i in range(1, 12)]
LEN = [duration(c) + 0.9 for c in CLIPS]  # pause after each line
frames, scene_starts = [], []


def scene(i):
    """Context: frames added inside are padded to the scene length."""
    class S:
        def __enter__(self):
            self.start = len(frames)
            scene_starts.append(self.start)

        def __exit__(self, *a):
            need = int(LEN[i] * FPS) - (len(frames) - self.start)
            if need > 0:
                frames.extend([frames[-1]] * need)
    return S()


def hold(img, sec):
    frames.extend([np.asarray(img)] * max(1, int(sec * FPS)))


def canvas():
    return Image.new("RGB", (W, H), BG)


def caption(d, text, y=H - 60):
    tw = d.textlength(text, font=SANS)
    d.rounded_rectangle([(W - tw) / 2 - 18, y - 10, (W + tw) / 2 + 18, y + 34], 10, fill=(40, 46, 58))
    d.text(((W - tw) / 2, y), text, font=SANS, fill=FG)


def card(lines, sec=2):
    img = canvas()
    d = ImageDraw.Draw(img)
    y = H / 2 - 40 * len(lines)
    for txt, font, col in lines:
        d.text(((W - d.textlength(txt, font=font)) / 2, y), txt, font=font, fill=col)
        y += 70 if font is TITLE else 44
    hold(img, sec)


def terminal(cmd, output, title, note):
    def base():
        img = canvas()
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([40, 70, W - 40, H - 90], 14, fill=(10, 12, 18), outline=(60, 66, 80))
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            d.ellipse([60 + i * 24, 88, 74 + i * 24, 102], fill=c)
        d.text((W / 2 - d.textlength(title, font=SANS_S) / 2, 84), title, font=SANS_S, fill=DIM)
        return img, d
    for k in range(0, len(cmd) + 1, 3):
        img, d = base()
        d.text((70, 130), "> " + cmd[:k] + "_", font=MONO, fill=ACC)
        frames.append(np.asarray(img))
    img, d = base()
    d.text((70, 130), "> " + cmd, font=MONO, fill=ACC)
    hold(img, 0.4)
    y = 170
    for line in output:
        d.text((70, y), line, font=MONO_S, fill=FG)
        y += 26
        hold(img, 0.2)
    caption(d, note)
    hold(img, 0.5)


def table(title, head, rows, colors, widths, note):
    img = canvas()
    d = ImageDraw.Draw(img)
    d.text((40, 28), title, font=BOLD, fill=FG)
    xs, y, rh = [40], 80, 40
    for w in widths:
        xs.append(xs[-1] + w)
    for i, h in enumerate(head):
        d.rectangle([xs[i], y, xs[i + 1], y + rh], fill=(52, 60, 76))
        d.text((xs[i] + 8, y + 9), h, font=SANS_S, fill=FG)
    y += rh
    for r, row in enumerate(rows):
        for i, cell in enumerate(row):
            d.rectangle([xs[i], y, xs[i + 1], y + rh], fill=colors[r].get(i, (250, 250, 250)), outline=(200, 204, 212))
            text = str(cell)
            while d.textlength(text, font=SANS_S) > widths[i] - 14 and len(text) > 3:
                text = text[:-4] + "..."
            d.text((xs[i] + 8, y + 10), text, font=SANS_S, fill=(20, 24, 32))
        y += rh
    caption(d, note)
    hold(img, 0.5)


def clean(lines):
    return [l.replace(str(REPO) + "\\", "") for l in lines if l.strip()]


with scene(0):
    card([("GRC consultant assistant", TITLE, FG), (T["sub"], SANS, ACC), (T["me"], SANS_S, DIM)])
with scene(1):
    card([(T["p1"], BOLD, FG), (T["p2"], SANS, FG), (T["p3"], SANS, DIM)])
with scene(2):
    terminal("py assistant.py fill velmora bank_security_review.xlsx",
             clean((SP / "out_fill.txt").read_text(encoding="utf-8").splitlines()), "Velmora Payments (fictional)", T["c_fill"])

wb = load_workbook(REPO / "workspaces/velmora/output/bank_security_review_filled.xlsx")
s = wb["Cloud"]
ci = {c.value: c.column for c in s[1]}
rows, colors = [], []
for r in range(2, 12):
    ans = s.cell(r, ci["Vendor response"])
    rows.append([s.cell(r, 1).value, s.cell(r, 2).value, ans.value, s.cell(r, ci["Assistant: ISO 27001 control"]).value,
                 s.cell(r, ci["Assistant: to check before sending"]).value])
    colors.append({2: GREEN if (ans.fill.fgColor.rgb or "").endswith("C6EFCE") else YELLOW})
with scene(3):
    table(T["t_en"], T["h_en"], rows, colors, [60, 330, 330, 230, 250], T["c_en"])
s = wb["Sécurité"]
rows = [[s.cell(r, 1).value, s.cell(r, 3).value, s.cell(r, 4).value, s.cell(r, 6).value] for r in range(4, 10)]
with scene(4):
    table(T["t_fr"], ["N°", "Question", "Réponse du fournisseur", "Contrôle"], rows, [{2: YELLOW}] * len(rows),
          [60, 420, 520, 200], T["c_fr"])
with scene(5):
    card([(T["s1"], BOLD, FG), (T["s2"], SANS, ACC), (T["s3"], SANS, DIM)])
with scene(6):
    terminal("py assistant.py gap brightlane 2027-01-15 --fr",
             clean((SP / "out_gap.txt").read_text(encoding="utf-8").splitlines()), "Brightlane AI (fictional)", T["c_gap"])
rep = (REPO / "workspaces/brightlane/output/gap_report_fr.md").read_text(encoding="utf-8").splitlines()
rows = [[c.strip() for c in l.strip("|").split("|")[:4]] for l in rep if l.startswith("| Clauses") or l.startswith("| A.")][:5]
with scene(7):
    table("Rapport d'écarts ISO 27001 (extrait)", ["Thème", "Exigences", "Maturité", "Non commencé"], rows,
          [{}] * len(rows), [380, 180, 180, 200], T["c_gap2"])
with scene(8):
    terminal("py assistant.py ai brightlane 2027-01-15" + (" --fr" if LANG == "fr" else ""),
             clean((SP / f"out_ai_{LANG}.txt").read_text(encoding="utf-8").splitlines()), "Brightlane AI (fictional)", T["c_ai"])
rep = (REPO / "workspaces/brightlane/output" / T["ai_report"]).read_text(encoding="utf-8").splitlines()
rows = [[c.strip().replace("**", "") for c in l.strip("|").split("|")] for l in rep if l.startswith("| AI-")]
rows = [[r[0], r[1], r[2], r[3], r[5]] for r in rows]
COL = {"Prohibited": RED, "Interdit": RED, "High-risk": YELLOW, "Haut risque": YELLOW, "Transparency duties": BLUE,
       "Obligations de transparence": BLUE, "Minimal risk": GREEN, "Risque minimal": GREEN}
with scene(9):
    table(T["t_ai"], T["h_ai"], rows, [{3: COL.get(r[3], (250, 250, 250))} for r in rows], [80, 300, 260, 300, 200], T["c_ai2"])
with scene(10):
    card([(T["e1"], TITLE, FG), (T["e2"], SANS, ACC), ("github.com/Yahmedd/grc-consultant-assistant", SANS, FG),
          ("ahmedmejbri.me", SANS_S, DIM)])
frames.extend([frames[-1]] * FPS)  # one quiet second at the end

silent = OUT.with_suffix(".silent.mp4")
imageio.mimsave(silent, frames, fps=FPS, codec="libx264", quality=8, macro_block_size=16)

# voice track: each clip starts with its scene
inputs, filters = [], []
for i, (clip, start) in enumerate(zip(CLIPS, scene_starts)):
    inputs += ["-i", str(clip)]
    ms = int(start / FPS * 1000) + 300
    filters.append(f"[{i + 1}:a]adelay={ms}|{ms}[a{i}]")
mix = "".join(f"[a{i}]" for i in range(len(CLIPS)))
filters.append(f"{mix}amix=inputs={len(CLIPS)}:normalize=0[aout]")
subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-i", str(silent), *inputs, "-filter_complex", ";".join(filters),
                "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest", str(OUT)],
               check=True)
silent.unlink()
print(f"{OUT} {len(frames) / FPS:.1f}s")
