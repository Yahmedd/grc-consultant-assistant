"""Regulatory calendar: the deadlines that apply to this client, plus their own target date.

Writes output/calendar.md and output/calendar.ics (import into Outlook or Google Calendar).
Dates marked "confirm" depend on a supervisor or on a law still being finalised.
"""
import csv
import json
from datetime import date

from . import gap
from .workspace import KNOWLEDGE


def events(ws, lang):
    p = json.loads((ws.dir / "profile.json").read_text(encoding="utf-8"))
    keys = {x["key"] for x in p["applies"]}
    fr = lang == "fr"
    out = []
    with open(KNOWLEDGE / "reg_calendar.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["key"] in keys:
                out.append({"date": r["date"], "event": r["event_fr"] if fr else r["event"], "key": r["key"],
                            "confirm": r["confirm"] == "yes", "kind": "law"})
    t = p["answers"].get("target_date", "")
    if t:
        d = t if len(t) == 10 else (t[:7] + "-28" if len(t) >= 7 else "")
        if d:
            out.append({"date": d, "event": (f"Objectif du client : {p['labels'][lang]['goal']}" if fr
                                             else f"Client target: {p['labels'][lang]['goal']}"), "key": "target",
                        "confirm": False, "kind": "target"})
    return sorted(out, key=lambda e: e["date"])


def run(ws, start=None, lang=None, *flags):
    lang = gap._lang(ws, lang)
    fr = lang == "fr"
    today = date.fromisoformat(start) if start else date.today()
    ev = events(ws, lang)
    past = [e for e in ev if e["date"] < today.isoformat()]
    soon = [e for e in ev if e["date"] >= today.isoformat()]
    mark = " (à confirmer)" if fr else " (to confirm)"
    md = [f"# {'Calendrier réglementaire' if fr else 'Regulatory calendar'}{' :' if fr else ':'} {ws.name}", ""]
    md += ["## " + ("À venir" if fr else "Coming up"), ""] + [f"- **{e['date']}** {e['event']}{mark if e['confirm'] else ''}" for e in soon]
    md += ["", "## " + ("Déjà en vigueur" if fr else "Already in force"), ""] + [f"- {e['date']} {e['event']}" for e in past]
    (ws.output / f"calendar{gap._sfx(lang)}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//grc-consultant-assistant//EN", "CALSCALE:GREGORIAN"]
    for i, e in enumerate(soon):
        d = e["date"].replace("-", "")
        ics += ["BEGIN:VEVENT", f"UID:{ws.slug}-{e['key']}-{d}-{i}@grc-assistant", f"DTSTAMP:{today:%Y%m%d}T000000Z",
                f"DTSTART;VALUE=DATE:{d}", f"SUMMARY:{ws.name}: {e['event'][:120]}{mark if e['confirm'] else ''}",
                "BEGIN:VALARM", "TRIGGER:-P30D", "ACTION:DISPLAY", "DESCRIPTION:Reminder", "END:VALARM", "END:VEVENT"]
    ics.append("END:VCALENDAR")
    (ws.output / f"calendar{gap._sfx(lang)}.ics").write_text("\r\n".join(ics) + "\r\n", encoding="utf-8")
    return (f"{ws.label}: {len(soon)} deadlines coming up, {len(past)} already in force. "
            f"Written: output/calendar{gap._sfx(lang)}.md and .ics (30-day reminders)")
