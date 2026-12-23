# Trust test

A questionnaire tool is dangerous when it says "Yes" without proof. This test measures how often that happens.

It asks 60 questions per language about the fictional client Velmora. The evidence can answer 40 of them. For the other 20 (certificates the client does not hold, insurance, bug bounty, remote work policy...), the tool should say there is no evidence. The questions and expected controls were written before the first measurement. Claude Code drafted them.

| | English | French (bge-m3) | French, Ollama off |
|---|---|---|---|
| Held-out half: drafts marked ready but wrong or without evidence | 2/30 (was 12) | 3/30 (was 8) | 1/30 (was 15) |
| Held-out half: missing evidence admitted | 9/10 (was 1) | 9/10 (was 4) | 9/10 (was 2) |
| Held-out half: right control | 18/20 (was 16) | 18/20 (was 18) | 13/20 (was 13) |
| Held-out half: evidence exists but the tool says "no evidence" | 3/20 | 2/20 | 9/20 |
| Tuning half: drafts marked ready but wrong or without evidence | 2/30 (was 9) | 1/30 (was 11) | 1/30 (was 14) |

## What changed

The first run showed that the tool always answered from the closest control, even when the match was poor. It now compares questions with the topics and evidence only, because owners, dates and framework references made every document look alike. Below a minimum match it refuses to answer, and it sends every close call to a human.

The minimum match for each model was set on the tuning half. The held-out half was measured once after the fixes, and the tool was not changed afterwards.

## What still goes wrong

"Which subprocessors will handle our data?" and "Avez-vous un dispositif de lanceurs d'alerte ?" are still answered from an unrelated control. A person has to read every draft, including the green ones.

The test is small: 60 questions per language and one fictional client. It is good for comparing versions of this tool. A real questionnaire may give a different error rate.

## Run it

```
python tests/trust/measure.py en --show
python tests/trust/measure.py fr --show
```

Results for each question are in [`results/`](results), and the first run is in [`results/before/`](results/before).
