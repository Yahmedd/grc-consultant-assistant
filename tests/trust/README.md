# Trust test

A questionnaire tool is dangerous when it says "Yes" without proof. This test measures how often that happens.

60 questions per language on the fictional client Velmora: 40 that the evidence can answer, 20 that it cannot (certificates it does not hold, insurance, bug bounty, remote work policy...). The right behaviour for those 20 is to say so. The questions and expected controls were written before the first measurement.

| | English | French (bge-m3) | French, Ollama off |
|---|---|---|---|
| **Unsafe drafts, held-out half**: marked ready but wrong or without evidence | **2/30** (was 12) | **3/30** (was 8) | **1/30** (was 15) |
| Missing evidence admitted, held-out half | 9/10 (was 1) | 9/10 (was 4) | 9/10 (was 2) |
| Right control, held-out half | 18/20 (was 16) | 18/20 (was 18) | 13/20 (was 13) |
| Price to pay: evidence exists but the tool says "no evidence" | 3/20 | 2/20 | 9/20 |
| Unsafe drafts, tuning half | 2/30 (was 9) | 1/30 (was 11) | 1/30 (was 14) |

**What changed.** The first run showed that the tool always answered from the closest control, even at a low match. Three fixes: compare questions with the topics and evidence only (owner, dates and framework references made every document look alike), refuse below a minimum match, and send every close call to a human.

**How the limits were set.** On the tuning half only. The held-out half was measured once after the fixes, and nothing was changed afterwards.

**What still goes wrong.** "Which subprocessors will handle our data?" and "Avez-vous un dispositif de lanceurs d'alerte ?" are still answered from an unrelated control. That is why a person reads every draft, including the green ones.

**Limits of the test.** 60 questions, one fictional client, written by the same person as the tool. It compares versions of this tool; it does not promise the same rate on a real questionnaire.

```
python tests/trust/measure.py en --show
python tests/trust/measure.py fr --show
```

Detailed results, question by question: [`results/`](results), with the first run in [`results/before/`](results/before).
