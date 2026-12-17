# GRC consultant assistant

**Demo videos:** [English (1 min 25)](docs/demo.mp4) · [Français (1 min 32)](docs/demo_fr.mp4). A client's Excel questionnaire filled offline, an ISO 27001 gap analysis in French, and an AI Act screening. Every screen comes from real command output on the fictional demo clients; the voice-over is an AI voice (Microsoft neural voices through edge-tts), and the script is mine (`tests/make_demo_video.py`).

A command-line assistant for day-to-day GRC work: ISO 27001 maturity reports, supplier assessments, and draft answers to customer security questionnaires. It brings my earlier portfolio projects together in one tool, with one folder per client.

**Velmora Payments is a fictional company.** It is the only client published here. All evidence, scores and answers are invented and do not describe any real organisation.

## What it does

| Command | What you get |
|---|---|
| `py assistant.py maturity velmora` | ISO/IEC 27001:2022 maturity report (Markdown and HTML) from `assessment.csv`: score per domain, prioritised roadmap |
| `py assistant.py supplier velmora` | Supplier tiering, third-party security assessment with a go/no-go decision, ISO 27005 risk register, PCI DSS service provider check |
| `py assistant.py kb velmora` | Builds the client's knowledge base: one document per Annex A control with its evidence and the NIS2, DORA and SOC 2 requirements it answers |
| `py assistant.py answer velmora customer_questionnaire.csv` | Draft answers to a customer security questionnaire, with flags for a human reviewer |
| `py assistant.py ask velmora "Do you encrypt backups?"` | The controls and evidence that answer a question |
| `py assistant.py new acme "Acme Ltd"` | A new private client workspace |

Reports go to `workspaces/<client>/output/`. See [`workspaces/velmora/output`](workspaces/velmora/output) for the demo.

## How client data is protected

- **One folder per client.** Everything about a client lives in `workspaces/<client>/`.
- **Only the fictional demo is published.** `.gitignore` excludes every workspace except `velmora`, so a real client folder cannot be pushed by mistake.
- **Nothing leaves the machine.** Embeddings run locally (`BAAI/bge-base-en-v1.5`) and the vector store sits inside the client folder. No cloud API is called.
- **Answers come from evidence only.** No language model writes the answers, so the assistant cannot claim a control the client does not have. It answers "Yes", "Partially" or "Not yet" from the recorded status and flags anything not fully implemented, close calls, and questions that ask for a number the evidence does not give.
- **A human reviews before anything is sent.** Flagged answers are listed for review in every output.

## ISO 27001 gap analysis

My method for a readiness assessment, in three steps:

```
py assistant.py gap brightlane init          # gap.csv (118 requirements) + interview sheet
# interview the client, then set one status per line in gap.csv
py assistant.py gap brightlane 2027-01-15    # report, dated action plan, draft SoA
py assistant.py gap brightlane 2027-01-15 --fr   # same, in French
```

- **Scope:** clauses 4 to 10 and all 93 Annex A controls, described in my own words, each with an interview question (`knowledge/iso27001_requirements.csv`).
- **Scale:** not started 0, in progress 25, documented 50, implemented 75, evidenced 100 (proof an auditor would accept); `n/a` needs a written reason because it goes into the Statement of Applicability.
- **Priorities:** P1 = any clause gap (certification needs all of them) or an `n/a` without a reason, 30 days; P2 = control not started, 60 days; P3 = in progress or documented, 90 days; P4 = done but no proof yet, 90 days.
- **French or English:** add `--fr` (or set `"language": "fr"` in the client's `workspace.json`). The interview sheet, report, action plan and SoA come out in French (`*_fr` files, CSV with semicolons for French Excel), and statuses can be typed in French in `gap.csv` (non commencé, en cours, documenté, mis en œuvre, prouvé, non applicable). Same scores in both languages.
- **Outputs:** `gap_report.md` (maturity by theme, required documents, actions by priority), `gap_action_plan.csv` (owner and target date per action, opens in Excel), `soa_draft.csv`.

Demo on Brightlane AI, a fictional 30-person AI startup: maturity 31.1 % over 110 applicable requirements, 1 of 13 required documents written, 108 actions (26 P1). The figures were checked against an independent calculation. See `workspaces/brightlane/output/`.

## Evidence register and client dashboard

```
py assistant.py dashboard brightlane 2027-01-15         # add --fr for French
```

- **One register per client** (`register.csv`): ISO 27001 lines from the gap analysis (or the older evidence list), ISO 42001 lines, and for each ISO 27001 control the NIS2, DORA and SOC 2 requirements it also covers. Every module reads it: update the gap analysis and the questionnaire answers change with it (the knowledge base re-indexes itself when the evidence changes).
- **One-page dashboard** (`output/dashboard.html`): readiness, certification blockers, required documents, ISO 27001 and ISO 42001 status by theme, NIS2 / DORA / SOC 2 coverage derived from the same evidence, AI Act categories, suppliers, questionnaires, a filterable action plan and a searchable evidence register.
- A single offline HTML file (no external scripts or fonts), so it can be emailed to a client or printed to PDF. Light and dark themes; the status colours are a single-hue ordered ramp checked for colour-blind readers.

Demo: `workspaces/brightlane/output/dashboard.html` (AI startup) and `workspaces/velmora/output/dashboard.html` (fintech with suppliers), each also in French (`dashboard_fr.html`).

## EU AI Act screening and ISO 42001 gap check

```
py assistant.py ai brightlane init          # ai_systems.csv (inventory), aims_gap.csv, interview sheet
py assistant.py ai brightlane 2027-01-15    # add --fr for French
```

- **Inventory:** one row per AI system with yes/no answers (role, banned practice, regulated product, Annex III area, exception, profiling, chatbot, generated content, emotion recognition, deepfake, general-purpose model).
- **Classification:** prohibited, high-risk (Annex I product or Annex III area, with the Article 6(3) exception refused when the system profiles people), transparency duties or minimal risk, with the reason written out.
- **Obligations and dates** per system and role (provider or deployer), using the dates of the AI Act as amended by the Digital Omnibus (Regulation (EU) 2026/1744): banned practices and AI literacy since 2 Feb 2025, general-purpose models since 2 Aug 2025, transparency since 2 Aug 2026, Annex III high-risk from 2 Dec 2027, high-risk in regulated products from 2 Aug 2028.
- **ISO/IEC 42001:** clauses 4 to 10 and the 38 Annex A controls in my own words, scored like the ISO 27001 gap analysis. Each AI Act obligation shows the ISO 42001 items that would prove it, and the report lists the ISO 42001 controls that build on ISO 27001 work the client has already done.

Demo on Brightlane AI (fictional), 7 systems chosen to hit every rule: 1 prohibited (emotion recognition at work), 3 high-risk (CV screening as deployer, X-ray triage under medical device rules, employee scoring that profiles people), 1 with transparency duties (chatbot), 2 minimal (one through the narrow-task exception). ISO 42001 maturity 23.5 %, 8 of 29 linked controls reuse existing ISO 27001 work; figures checked against an independent calculation.

This is a first screening to confirm with legal counsel, not legal advice.

## Fill the customer's own Excel questionnaire

Customers send questionnaires as Excel files with their own layout. `fill` works on a copy of that file:

```
py assistant.py fill velmora bank_security_review.xlsx
```

- finds the question and answer columns on every sheet from the headers (French or English, title rows skipped);
- writes a draft answer only where the answer cell is empty, and keeps answers already written;
- French questions are matched with a multilingual model and answered with "Oui / Partiellement / Pas encore";
- adds three review columns (ISO 27001 control, evidence status, what to check) and colours each answer: green = ready, yellow = check before sending;
- never changes the original file. The result is `output/<file>_filled.xlsx`.

Test on a fictional bank questionnaire (one French sheet, one English sheet, `tests/build_demo_excel.py`):

| Sheet | Correct control |
|---|---|
| English (20 questions) | 19/20 |
| French (10 questions) | 8/10 |

The two French misses: data encryption matched information transfer (A.5.14 instead of A.8.24), and central logs matched event reporting (A.6.8 instead of A.8.15). Both land in yellow for review because French answers always need a translation check of the English evidence.

## Questionnaire accuracy

Each test questionnaire records the correct control for every question, so the tool scores itself. Two of the three sets were written as held-out tests and not used to tune anything.

| Question set | Correct control |
|---|---|
| Original 20 questions | 19/20 |
| Held-out set 1 (15) | 12/15 |
| Held-out set 2 (15, written last) | 14/15 |

Since 17 Dec 2026 the ISO 27001 control names and SOC 2 criteria are described in my own words instead of the official titles (copyright). Scores before that change were 19/20, 14/15 and 13/15.

The full history (control names, customer wording, overfitting check, model comparison) is in [grc-questionnaire-agent](https://github.com/Yahmedd/grc-questionnaire-agent).

## Where the parts come from

| Part | Earlier project |
|---|---|
| Maturity scoring and report | [iso27001-maturity-assessment-sample](https://github.com/Yahmedd/iso27001-maturity-assessment-sample) |
| Supplier assessment, risk register, PCI DSS check | [third-party-security-assessment-sample](https://github.com/Yahmedd/third-party-security-assessment-sample) |
| NIS2, DORA and SOC 2 to ISO 27001 mappings | [nis2-dora-iso27001-mapping](https://github.com/Yahmedd/nis2-dora-iso27001-mapping) |
| Retrieval approach | [isms-rag-platform](https://github.com/Yahmedd/isms-rag-platform) |

## Install

```
py -m venv .venv
.venv\Scripts\python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
.venv\Scripts\python -m pip install -r requirements.txt
```

`maturity` and `supplier` need only Python. The questionnaire commands download the embedding model (about 440 MB) on first use.

## How I work

[`methods/`](methods/README.md) holds my consultant methods in plain words: weekly vulnerability watch, incident procedure, tabletop exercise, secrets model choice, short policies, weekly management report. Each one becomes a module in a later phase.

## Roadmap

See [ROADMAP.md](ROADMAP.md): eight phases chosen from 2027 job requirements and EU deadlines (Cyber Resilience Act, AI Act, DORA, ISO/IEC 42001), and from what existing open-source GRC tools do not cover.

Author: Ahmed Mejbri, Security Engineer (ISO 27001 GRC and infrastructure security).

## How it was built

Built with Claude Code as a coding assistant. The design, GRC method, test sets and evaluation are mine.

## License

[PolyForm Noncommercial 1.0.0](LICENSE.md): free for learning, research and personal use. Commercial use (consulting work for clients, inclusion in a paid product or service) needs my written permission: contact me through [ahmedmejbri.me](https://ahmedmejbri.me).

The framework mappings describe public regulations (NIS2, DORA) and summarise ISO/IEC 27001, ISO/IEC 42001 and SOC 2 in my own words; those standards themselves belong to their publishers.
