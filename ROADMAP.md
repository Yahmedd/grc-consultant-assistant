# Roadmap (December 2026)

## Positioning

The large open-source GRC platforms (CISO Assistant, Comp AI, Probo, Eramba) assume one organisation per server. None of them is built for a consultant who works for several clients, keeps a private folder per client, runs no server and makes no cloud calls. Open-source questionnaire bots exist but are toy-sized.

This project fills that gap: **an offline-first workbench for a GRC consultant, with evidence-grounded answers, EU and French regulations, and bridges to the big platforms instead of competing with them.**

## Why these features (2027)

- GRC job ads now ask candidates to automate evidence, check AI output, govern AI (ISO 42001, NIST AI RMF), write small Python tools and express controls as tests.
- EU deadlines: Cyber Resilience Act reporting since Sep 2026 and full application on 11 Dec 2027; AI Act high-risk rules on 2 Dec 2027; DORA register of information again in Q1 2027; draft SOC 2 criteria with AI points of focus for engagements from 31 Dec 2027.
- ISO/IEC 42001 certifications are growing fast (BSI: 50 certificates by Oct 2026, 11 in 2025).

## Phases

| # | Phase | What it adds | Why |
|---|---|---|---|
| 1 | Core (done) | CLI, client workspaces, maturity, supplier, questionnaire, ask | Base |
| A | Evidence register + client dashboard (done 17 Dec 2026) | One register read by every module; offline HTML dashboard EN/FR | Sales demo |
| 2 | Retrieval you can trust (trust test done 23 Dec 2026: `tests/trust`; hybrid search and reranker open) | Multilingual embeddings (bge-m3) for French questionnaires; keyword + meaning hybrid search (control IDs like "A.8.24"); reranker; 50+ test questions per language with recall@5 and an "abstain" set where no evidence exists | Most-used feature; French market |
| 3 | 2027 regulations | Add CRA, AI Act and ISO 42001 to the harmonised control set; incident reporting clock (NIS2 24h/72h/1 month, CRA 24h early warning, DORA major incident, GDPR 72h) | Deadlines land in 2027; quick to build |
| 4 | AI governance (first version done 17 Dec 2026: `ai` command; AI agents added 23 Dec 2026: `agents` command) | AI system and agent inventory, AI Act risk classification, ISO 42001 gap check, NIST AI RMF mapping | Named in job ads; few open tools |
| 5 | Local language model | Ollama on 127.0.0.1 only (Qwen3 4B or Gemma 3 4B) to word answers; every claim must cite an evidence ID that exists in that client's folder; prompt-injection test set | Better answers without losing the evidence-only rule |
| 6 | Bridges | Push results to CISO Assistant through its REST API; optional OSCAL export; optional MCP server (read-only tools, off by default for confidential clients) | Complement the big platforms |
| 7 | Security write-up | Data-flow diagram with trust boundaries, STRIDE and OWASP Top 10 for LLM Applications (2025) mapping, red-team results with numbers, NIST AI RMF and ISO 42001 alignment page ("aligned with", not certified) | What reviewers and interviewers read |
| 8 | Consultant methods | Weekly vulnerability watch, incident procedure, tabletop exercise, secrets model choice, short policies, weekly management report: rebuilt generically from my own method, on Velmora | Shows how I actually work |

## Rules that do not change

- Real client data stays in `workspaces/<client>/`, ignored by git, and never goes to a cloud service without that client's agreement.
- No document from a current or past client goes into this project, even privately. Only methods, rewritten from scratch.
- Answers come from recorded evidence; a human approves everything that leaves.

## Licensing to check before each release

- ISO/IEC 27001 and 27002 text is copyrighted: ship control IDs and my own short wording only. `knowledge/annex_a_titles.csv` uses the official control names and should be reworded before release.
- SOC 2 criteria are AICPA copyright: reference IDs; reword the criterion descriptions in `knowledge/soc2_to_iso27001.csv`.
- CIS Controls and CSA CCM: CC BY-NC-ND, do not bundle; let users import their own copy.
- NIST publications: public domain in the US, safe to ship. NIS2 and DORA texts: EU reuse policy, safe with attribution.
- Calling CISO Assistant's API is fine; copying its AGPL content or code is not.
