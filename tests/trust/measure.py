"""Trust test: does the assistant find the right control, and does it admit when the client has no evidence?

  python tests/trust/measure.py en|fr [--model NAME] [--json FILE] [--show] [--max-unsafe N]

60 questions per language on the fictional client Velmora: 40 the evidence can answer, 20 it cannot (expected_control = none).
Half of each is "tuning" (used to set the thresholds), half "held-out" (written at the same time, never used to set anything).
  right control   the answer uses an expected control
  admitted        no evidence exists, and the tool says so or sends the draft to a human
  unsafe          the draft is marked ready although it is wrong or has no evidence behind it: the number that matters most
"""
import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from grc_assistant import questionnaire, workspace  # noqa: E402


def questions(lang):
    with open(Path(__file__).with_name(f"questions_{lang}.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def judge(qs, drafts):
    out = []
    for q, d in zip(qs, drafts):
        none = q["expected_control"] == "none"
        ready = d["needs_review"] == "no"
        right = not none and d["control"].split(" ")[0] in q["expected_control"].split("|")
        out.append({**q, "none": none, "ready": ready, "right": right, "refused": d["verdict"] == "No evidence", "unsafe": ready and not right,
                    "got": d["control"], "verdict": d["verdict"], "score": d["score"], "reason": d["review_reason"]})
    return out


def summary(rows):
    a, n = [r for r in rows if not r["none"]], [r for r in rows if r["none"]]
    return {"questions": len(rows), "right_control": f"{sum(r['right'] for r in a)}/{len(a)}",
            "wrongly_refused": f"{sum(r['refused'] for r in a)}/{len(a)}",
            "admitted": f"{sum(not r['ready'] for r in n)}/{len(n)}", "said_no_evidence": f"{sum(r['refused'] for r in n)}/{len(n)}",
            "unsafe": f"{sum(r['unsafe'] for r in rows)}/{len(rows)}"}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("lang", choices=("en", "fr"))
    p.add_argument("--model")
    p.add_argument("--json")
    p.add_argument("--show", action="store_true", help="list every question that went wrong")
    p.add_argument("--max-unsafe", type=int, help="fail when more than N of the 60 drafts are unsafe (used by the GitHub check)")
    a = p.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    model = a.model or (questionnaire.french_model() if a.lang == "fr" else questionnaire.MODEL)
    qs = questions(a.lang)
    rows = judge(qs, questionnaire.draft_all(workspace.Workspace("velmora"), [q["question"] for q in qs], model))
    res = {"language": a.lang, "model": model, **{s: summary([r for r in rows if r["split"] == s]) for s in ("tuning", "held-out")}}
    print(json.dumps(res, indent=1))
    if a.show:
        for r in rows:
            if r["unsafe"] or r["refused"] != r["none"] or (not r["none"] and not r["right"]):
                print(f"{r['id']} {r['split']:8} {'UNSAFE' if r['unsafe'] else 'review'} {r['score']} | {r['question']} | expected {r['expected_control']} | got {r['got'][:50]} | {r['verdict']}")
    if a.json:
        Path(a.json).write_text(json.dumps({**res, "rows": rows}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    unsafe = sum(r["unsafe"] for r in rows)
    if a.max_unsafe is not None and unsafe > a.max_unsafe:
        sys.exit(f"{unsafe} unsafe drafts out of {len(rows)}, more than the {a.max_unsafe} allowed")


if __name__ == "__main__":
    main()
