"""Narrated walkthrough of the client dashboard (fictional Velmora demo), in English or French.

Usage: py tests/make_dashboard_video.py <en|fr> [workspace]
1. Headless Edge takes a tall screenshot of each dashboard section (real page, real data).
2. edge-tts records one narration clip per scene (Microsoft neural voices, demo text only).
3. Pillow + ffmpeg render a slow scroll over each section with captions, then add the voice.
Output: docs/dashboard_demo.mp4 or docs/dashboard_demo_fr.mp4
"""
import asyncio
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import edge_tts
import imageio.v2 as imageio
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

LANG = sys.argv[1] if len(sys.argv) > 1 else "en"
SLUG = sys.argv[2] if len(sys.argv) > 2 else "velmora"
ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "workspaces" / SLUG / "output" / ("dashboard_fr.html" if LANG == "fr" else "dashboard.html")
OUT = ROOT / "docs" / ("dashboard_demo_fr.mp4" if LANG == "fr" else "dashboard_demo.mp4")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
VOICE = {"en": "en-US-BrianNeural", "fr": "fr-FR-RemyMultilingualNeural"}[LANG]
W, H, FPS = 1280, 720, 24
SHOT_W, SHOT_H, SIDEBAR = 1440, 2000, 232
F = "C:/Windows/Fonts/"
SANS, BOLD, TITLE = ImageFont.truetype(F + "arial.ttf", 25), ImageFont.truetype(F + "arialbd.ttf", 30), ImageFont.truetype(F + "arialbd.ttf", 52)
BG, FG, DIM, ACC = (16, 20, 28), (236, 238, 242), (150, 158, 170), (106, 171, 241)

# section, how far to scroll (px of the screenshot), narration, caption
SCENES = {
    "en": [
        (None, 0, "This is my GRC consultant assistant. It takes a client from the first call to the board report, offline, in English or French.", ""),
        ("profile", 650, "It starts with a scoping questionnaire. From the answers, it decides which laws apply, why, and who checks them. For this payment company: GDPR, DORA and the AI Act by law, and PCI DSS, ISO 27001 and SOC 2 from customers.",
         "Scoping: what applies, why, and who checks it"),
        ("overview", 250, "Management gets a short written summary: readiness, certification blockers, and overdue actions.", "A summary management can read in a minute"),
        ("steps", 60, "The engagement runs in order, from scoping to monthly reviews, and the tool always shows the next command to run.", "The engagement in order, with the next step"),
        ("glance", 1150, "Then the charts: readiness for each regulation, documents received, progress since the first report, the plan over time, and supplier risk before and after treatment.",
         "Charts for non-technical readers"),
        ("deadlines", 420, "Every deadline that applies sits on one timeline. And if an incident happens, the clocks are ready: who to tell, and how fast.", "Regulatory calendar and incident clocks"),
        ("iso", 250, "Behind the charts: ISO 27001 status by theme, and DORA, SOC 2 and GDPR coverage from the same evidence.", "One piece of evidence counts everywhere"),
        ("actions", 150, "And a dated action plan with owners, ready for follow-up.", "Dated action plan with owners"),
        (None, 0, "AI prepares, I check every line, and client data stays on my machine. Ahmed Mejbri, GRC consultant.", ""),
    ],
    "fr": [
        (None, 0, "Voici mon assistant de consultant GRC. Il accompagne un client du premier appel jusqu'au rapport de direction, hors ligne, en français ou en anglais.", ""),
        ("profile", 650, "Tout commence par un questionnaire de cadrage. À partir des réponses, l'outil identifie les lois qui s'appliquent, pourquoi, et qui contrôle. Pour cette société de paiement : le RGPD, DORA et l'AI Act par la loi, PCI DSS, l'ISO 27001 et SOC 2 par les clients.",
         "Cadrage : ce qui s'applique, pourquoi, et qui contrôle"),
        ("overview", 250, "La direction reçoit une synthèse courte : niveau de préparation, points bloquants et actions en retard.", "Une synthèse lisible en une minute"),
        ("steps", 60, "La mission suit un ordre précis, du cadrage aux revues mensuelles, et l'outil indique toujours la prochaine commande.", "La mission dans l'ordre, avec l'étape suivante"),
        ("glance", 1150, "Viennent ensuite les graphiques : préparation par réglementation, documents reçus, progrès depuis le premier rapport, plan dans le temps, et risque fournisseurs avant et après traitement.",
         "Des graphiques pour les non-techniciens"),
        ("deadlines", 420, "Toutes les échéances applicables sont sur une seule frise. Et en cas d'incident, les délais sont prêts : qui prévenir, et en combien de temps.", "Calendrier réglementaire et délais d'incident"),
        ("iso", 250, "Derrière les graphiques : le statut ISO 27001 par thème, et la couverture DORA, SOC 2 et RGPD à partir des mêmes preuves.", "Une preuve compte partout"),
        ("actions", 150, "Et un plan d'action daté, avec des responsables, prêt pour le suivi.", "Plan d'action daté avec responsables"),
        (None, 0, "L'IA prépare, je vérifie chaque ligne, et les données client restent sur ma machine. Ahmed Mejbri, consultant GRC.", ""),
    ],
}[LANG]
CARDS = {"en": (("GRC consultant assistant", "From the first call to the board report"), ("Ahmed Mejbri", "AI prepares. I check every line. Client data stays on my machine.")),
         "fr": (("Assistant de consultant GRC", "Du premier appel au rapport de direction"), ("Ahmed Mejbri", "L'IA prépare. Je vérifie chaque ligne. Les données restent sur ma machine."))}[LANG]


def shoot(section, path):
    url = PAGE.as_uri() + f"#only={section}"
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--blink-settings=preferredColorScheme=1", f"--window-size={SHOT_W},{SHOT_H}",
                    "--virtual-time-budget=6000", f"--screenshot={path}", url], check=True, capture_output=True)


async def speak(text, path):
    await edge_tts.Communicate(text, VOICE, rate="+4%").save(str(path))


def duration(mp3):
    err = subprocess.run([FFMPEG, "-i", str(mp3)], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    return lines + [cur]


def title_card(top, sub):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.text(((W - d.textlength(top, font=TITLE)) / 2, H / 2 - 70), top, font=TITLE, fill=FG)
    y = H / 2 + 10
    for line in wrap(d, sub, BOLD, W - 200):
        d.text(((W - d.textlength(line, font=BOLD)) / 2, y), line, font=BOLD, fill=ACC)
        y += 44
    d.rectangle([W / 2 - 40, H / 2 - 92, W / 2 + 40, H / 2 - 88], fill=ACC)
    return img


def caption(img, text):
    if not text:
        return img
    img = img.copy()
    d = ImageDraw.Draw(img, "RGBA")
    tw = d.textlength(text, font=SANS)
    x0, y0 = (W - tw) / 2 - 22, H - 78
    d.rounded_rectangle([x0, y0, x0 + tw + 44, y0 + 50], 12, fill=(16, 20, 28, 225))
    d.text((x0 + 22, y0 + 11), text, font=SANS, fill=FG)
    return img


def main():
    tmp = Path(tempfile.mkdtemp(prefix="dashvid_"))
    clips, shots = [], []
    for i, (sec, _, text, _) in enumerate(SCENES):
        clip = tmp / f"{i:02d}.mp3"
        asyncio.run(speak(text, clip))
        clips.append(clip)
        if sec:
            p = tmp / f"{sec}.png"
            shoot(sec, p)
            im = Image.open(p).convert("RGB")
            shots.append(im.crop((SIDEBAR, 0, im.width, im.height)))
        else:
            shots.append(None)
    lens = [duration(c) + 0.8 for c in clips]
    silent = tmp / "video.mp4"
    writer = imageio.get_writer(str(silent), fps=FPS, codec="libx264", quality=6, macro_block_size=1)
    prev = None
    for i, (sec, scroll, _, cap) in enumerate(SCENES):
        n = int(lens[i] * FPS)
        for f in range(n):
            t = f / max(1, n - 1)
            if shots[i] is None:
                frame = title_card(*CARDS[0 if i == 0 else 1])
            else:
                im = shots[i]
                cw = im.width
                ch = int(cw * H / W)
                ease = t * t * (3 - 2 * t)
                y = int(min(scroll, im.height - ch) * ease)
                zoom = 1.0 + 0.03 * ease
                zw, zh = int(cw / zoom), int(ch / zoom)
                frame = caption(im.crop((0, y, zw, y + zh)).resize((W, H), Image.LANCZOS), cap)
            arr = np.asarray(frame)
            if prev is not None and f < int(0.35 * FPS):
                a = f / (0.35 * FPS)
                arr = (prev * (1 - a) + arr * a).astype(np.uint8)
            writer.append_data(arr)
            last = arr
        prev = last.astype(np.float32)
    writer.close()
    audio = tmp / "voice.m4a"
    inputs = sum((["-i", str(c)] for c in clips), [])
    pads = "".join(f"[{i}]apad=pad_dur=0.8[a{i}];" for i in range(len(clips)))
    cat = "".join(f"[a{i}]" for i in range(len(clips))) + f"concat=n={len(clips)}:v=0:a=1[out]"
    subprocess.run([FFMPEG, "-y", *inputs, "-filter_complex", pads + cat, "-map", "[out]", "-c:a", "aac", "-b:a", "128k", str(audio)],
                   check=True, capture_output=True)
    OUT.parent.mkdir(exist_ok=True)
    subprocess.run([FFMPEG, "-y", "-i", str(silent), "-i", str(audio), "-c:v", "copy", "-c:a", "copy", "-shortest", str(OUT)],
                   check=True, capture_output=True)
    print(f"{OUT.name}: {sum(lens):.0f} s, {len(SCENES)} scenes")


if __name__ == "__main__":
    main()
