# GRC consultant assistant

[![Tests](https://github.com/Yahmedd/grc-consultant-assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/Yahmedd/grc-consultant-assistant/actions/workflows/tests.yml)

**Demo videos:** [English (1 min 25)](docs/demo.mp4) · [Français (1 min 32)](docs/demo_fr.mp4). **Dashboard walkthrough:** [English (1 min 18)](docs/dashboard_demo.mp4) · [Français (1 min 25)](docs/dashboard_demo_fr.mp4). A client's Excel questionnaire filled offline, an ISO 27001 gap analysis in French, and an AI Act screening. Every screen comes from real command output on the fictional demo clients; the voice-over is an AI voice (Microsoft neural voices through edge-tts), and the script is mine (`tests/make_demo_video.py`).

A command-line assistant for day-to-day GRC work: ISO 27001 maturity reports, supplier assessments, and draft answers to customer security questionnaires. It brings my earlier portfolio projects together in one tool, with one folder per client.

**Velmora Payments and Brightlane AI are fictional companies.** They are the only two clients published here. All evidence, scores and answers are invented and do not describe any real organisation.

## What it does

| Command | What you get |
|---|---|
| `py assistant.py maturity velmora` | ISO/IEC 27001:2022 maturity report (Markdown and HTML) from `assessment.csv`: score per domain, prioritised roadmap |
| `py assistant.py supplier velmora` | Supplier tiering, third-party security assessment with a go/no-go decision, ISO 27005 risk register, PCI DSS service provider check |
| `py assistant.py kb velmora` | Builds the client's knowledge base: one document per Annex A control with its evidence and the NIS2, DORA and SOC 2 requirements it answers |
| `py assistant.py answer velmora customer_questionnaire.csv` | Draft answers to a customer security questionnaire, with flags for a human reviewer |
| `py assistant.py ask velmora "Do you encrypt backups?"` | The controls and evidence that answer a question |
| `py assistant.py agents brightlane` | AI agent register: risks per agent and questions for each owner |
| `py assistant.py new acme "Acme Ltd"` | A new private client workspace |

Reports go to `workspaces/<client>/output/`. See [`workspaces/velmora/output`](workspaces/velmora/output) and [`workspaces/brightlane/output`](workspaces/brightlane/output) for the demos.

## How client data is protected

- **One folder per client.** Everything about a client lives in `workspaces/<client>/`.
- **Only the two fictional demos are published.** `.gitignore` excludes every workspace except `velmora` and `brightlane`, so a real client folder cannot be pushed by mistake.
- **Nothing leaves the machine.** Embeddings run locally (`BAAI/bge-base-en-v1.5`, and `bge-m3` in Ollama on 127.0.0.1 for French) and the vector store sits inside the client folder. No cloud API is called.
- **Answers come from evidence only.** No language model writes the answers, so the assistant cannot claim a control the client does not have. It answers "Yes", "Partially" or "Not yet" from the recorded status, says "No evidence" when nothing recorded matches the question, and flags anything not fully implemented, close calls, and questions that ask for a number the evidence does not give.
- **A human reviews before anything is sent.** Flagged answers are listed for review in every output.

## Scoping and the engagement in order

Every engagement starts like a consultancy kick-off: a scoping questionnaire, then the work in a fixed order.

```
py assistant.py intake velmora init      # intake.xlsx: 26 questions with drop-downs, to send to the client
py assistant.py intake velmora           # what applies and why, regulators, open questions
py assistant.py next velmora             # the steps in order, what is done, the exact command to run next
```

- **Questions a client can answer:** country, activity, size, languages, personal and health data, card data, software sold, AI use, financial or public-sector customers, customer demands (ISO 27001, SOC 2), goal, target date, current state.
- **First screening rules** for the EU, France, the UK, Tunisia and Morocco: GDPR, NIS2 (essential or important entity, size thresholds), DORA (financial entity or ICT supplier), PCI DSS, Cyber Resilience Act, AI Act (role), HDS, OIV, SecNumCloud, SOC 2, ISO 27001 and ISO 42001. Each result says whether it is **imposed by law, required by customers or chosen**, why, which regulator or body checks it, and key dates. What was checked and does not apply is listed too; uncertain cases are marked "to confirm".
- **Outputs:** `profile.json`, `output/scoping.md` and `scoping_fr.md`. The dashboard opens with the client profile and the engagement steps, and only shows the regulation rings that apply.
- Rebuild the demo intakes with `py tests/build_demo_intake.py`.

## From the intake to the deliverables

```
py assistant.py proposal velmora                        # phases, days, week plan, price range (day_rate in workspace.json)
py assistant.py evidence velmora 2027-01-15             # evidence_request.xlsx: documents to collect, sent to the client
py assistant.py calendar velmora                        # deadlines that apply + calendar.ics (30-day reminders)
py assistant.py incident velmora "2027-01-20 14:30" --personal-data --major
py assistant.py policy velmora all [--polish]           # draft policies from the client profile
```

- **Evidence request list:** 47 documents in `knowledge/evidence_catalog.csv`, each tied to the laws that need it and the ISO 27001 controls it proves, with "what good looks like". Only what applies to the client is kept; one document that serves GDPR, NIS2 and DORA is asked once. Documents already proven in the register are marked received. The Excel has a status drop-down; when the client sends it back, their statuses are kept on the next run, and the dashboard shows a "documents received" ring.
- **Proposal:** starting estimate from size and the frameworks that apply (kick-off, document review, gap assessment, risk, each regulation, suppliers, policies, internal audit, certification support, monthly steering), checked against the client's target date. A starting point to adjust, not a quote.
- **Regulatory calendar:** dates from `knowledge/reg_calendar.csv` filtered by what applies, plus the client's own target; dates that depend on a supervisor or on a law still being finalised are marked "to confirm".
- **Incident clock:** from the detection time, every notification that applies and its deadline: GDPR 72 h, NIS2 24 h / 72 h / 1 month, DORA 24 h / 72 h / 1 month, CRA 24 h / 72 h, PCI DSS acquirer, AI Act serious incidents, contracts and insurance. The same table goes into the incident procedure and onto the dashboard.
- **Policies:** information security, access control, incident response, supplier security, AI use and data protection, in English or French, written from my own templates and the client's answers. `--polish` asks a local model (Ollama on 127.0.0.1 only) to improve the wording while keeping every heading, name and deadline; the polished copy is saved next to the draft for review.
- **ISMS pack:** `py assistant.py isms velmora 2027-01-15 [--fr]` writes the documents an ISO 27001 auditor asks for, filled from the client's answers and current status: scope, context and interested parties, risk method, risk register with treatment plan (13 typical risks kept when they fit the profile; residual risk drops as linked controls are proven), measurable objectives from today's figures, training plan, 12-month internal audit programme, a management review prefilled with readiness, open actions and upcoming legal dates, a corrective action log and a document register. Every register is also a sheet in `isms_registers.xlsx` with drop-downs. Drafts to review with the client, in my own wording.
- **Threat watch:** `py assistant.py watch velmora` (default: last 7 days, so it can run weekly) reads public official alerts, the CISA list of flaws attackers are using now and the CERT-FR alerts and advisories, and matches them against the products in the client's `tech_stack.csv` (drafted from the intake). Each match gets a fix-within deadline: 3 days if exploited and reachable from the internet, 7 if exploited, 14 if internet-facing, 30 otherwise. It writes a short report and a dated JSON record (proof for ISO 27001 A.5.7 and A.8.8), and when exploited flaws are found the ISMS risk register raises the likelihood of "a known flaw is exploited before it is patched". Nothing touches the client's systems: it says what to check first, and a vulnerability scan confirms. Feeds are cached once a day in `workspaces/_feeds/` and the last copy is used offline.
- **Scan import:** `py assistant.py scan velmora scans/openvas_2026-12-18.csv` reads an OpenVAS/Greenbone or Nessus CSV export (columns found by name), groups findings per vulnerability with the hosts it hits, and checks every CVE against the whole CISA exploited list. Deadlines: 3 days for an exploited flaw that is critical or used by ransomware, 7 for any exploited flaw, then 14 / 30 / 90 days by severity. Each import is compared with the previous one (new, still open, fixed), so a weekly scan becomes a trend the client can show an auditor (ISO 27001 A.8.8). Exploited flaws found on the client's own hosts raise the ISMS risk "a known flaw is exploited" by two levels. The tool only reads the export; the scan itself runs under the client's written authorisation. The demo scans are fictional (private IPs, `.example` names) with real public CVE IDs.
- **Business continuity pack** (separate module, `grc_assistant/continuity/`): `py assistant.py continuity velmora` drafts a BIA per business activity from the sector and asset list (`bia.csv`: maximum downtime, recovery target, data loss accepted, four impact scores, dependencies, degraded mode), then writes six documents: the BIA, continuity strategies with the gaps to close, the business continuity plan (activation, recovery order, who to tell and by when, using the same regulator clocks as incident mode), the IT recovery plan (systems in recovery order, backups, recovery steps), crisis management (crisis cell, outside contacts, first hour, decision log) and a tabletop exercise built from the client's own risks, with its evaluation sheet. Plus a workbook. Gaps it finds: recovery targets longer than the downtime allowed, draft figures not yet confirmed, critical activities with no minimum staff, suppliers whose contracts must state a recovery time, and data that needs continuous replication. The audit readiness check now looks for the plans (Stage 1) and an exercise in the last 12 months (Stage 2). Covers ISO 27001 A.5.29-A.5.30, the ISO 22301 BIA/strategy/plan/exercise steps and DORA Art. 11-12, in my own wording.
- **EBIOS Risk Manager analysis** (separate module, `grc_assistant/ebios/`): `py assistant.py ebios velmora [date] [--fr]` drafts the five workshops of the French risk method (ANSSI's EBIOS RM) from files the other modules already keep, and writes EBIOS-01 to EBIOS-05 plus a workbook. Workshop 1: missions, business values (the BIA activities and the key information) with their supporting assets from `assets.csv`, feared events scored 1 to 4 (the sector template, raised by the BIA impacts and the ISMS risk register), and the security baseline from the ISO 27001 register. Workshop 2: risk sources and what they are after (`ebios_sources.csv`: motivation, resources, activity; a pair scoring 8/12 or more is retained, the client can override). Workshop 3: the ecosystem map from the suppliers and `tech_stack.csv`, each stakeholder scored on dependency, penetration, maturity and trust, the most dangerous flagged, then the strategic scenarios and the measures for the risky stakeholders. Workshop 4: attack sequences in four phases mapped to MITRE ATT&CK techniques, with likelihood V1 to V4; exploited flaws in the latest scan or threat watch raise it, the same way as in the ISMS risk register. Workshop 5: risk maps before and after treatment, a treatment plan whose measures are linked to Annex A controls and their current status, and the residual risks with an owner and a line for acceptance. The drafts fit the sector: a payment institution gets fraud, cybercrime groups and card data; an AI SaaS gets model and data theft and the software supply chain. Every drafted value is marked "[TO CONFIRM in workshop]". It is a step in `next` for clients in France, and the dashboard shows each risk before and after treatment. The audit readiness check accepts an approved EBIOS analysis (EBIOS-05) as the risk assessment and treatment plan. My own wording, not the ANSSI guide's.
- **Certification audit readiness:** `py assistant.py audit velmora` gives a Ready / Not yet verdict for the ISO 27001 Stage 1 audit (documents written, complete and approved, including the Statement of Applicability) and Stage 2 (ISMS running 3+ months, internal audit, management review after it, training, fresh proof, no expired exception, no overdue P1 action, no exploited flaw left open). Each gap is a blocker (likely major nonconformity) or a watch point, with what to do. Approvals, audits, reviews and training are recorded in `isms_records.csv`. The dashboard overview shows both stages. A self-check in my own words, not a certification body's checklist.
- **Statement of Applicability:** the ISMS pack now includes it (document 11 and a sheet): all 93 Annex A controls, applicable or not, each justified by the risks it treats or by why it is left out, with status and proof.
- **Vulnerabilities on the dashboard:** when a scan or threat watch exists, the dashboard gets a Vulnerabilities section: flaws attackers use now, what to fix within 7 days, what was fixed since the last scan, open vulnerabilities per scan, the fix list, and the latest threat-watch alerts. The summary opens with the exploited flaws found.
- **Export to CISO Assistant:** `py assistant.py ciso velmora 2027-01-15` writes `output/ciso_assistant/`: assets, applied controls (what is in place plus the dated action plan), evidence records with expiry, and ISO 27001 audit results, in the column names of [CISO Assistant](https://github.com/intuitem/ciso-assistant-community)'s documented data import, plus an IMPORT guide. The client can keep running the ISMS in a free open-source tool after the engagement. Only the file format is used, none of its code (AGPL-3.0). Not yet tested against a running CISO Assistant: the import screen is in the Pro edition, Community imports through the API, and requirement IDs should be checked against the framework template.
- **Honest regulation scores:** each line of the NIS2, DORA, GDPR and SOC 2 mappings says whether ISO 27001 covers the requirement fully, partly or not at all (an idea from open-source GRC tools such as CISO Assistant, rewritten). A partial match counts for 50% at most, and a gap for 0, until the extra work is recorded as done in `framework_extras.csv`. Rows that apply to others (DORA Art. 31-44) are skipped. The dashboard shows how many items still need work beyond ISO 27001.
- **Exceptions register:** `exceptions.csv` per client: the rule not met, why, the compensating measure, who approved it and when it ends. It is a document and a sheet in the ISMS pack, and the dashboard lists them and flags expired ones in the summary.
- **Document control:** every policy and ISMS document opens with its reference, version, Draft status, owner, approver, classification and what it covers, and ends with a version history. Policies end with "What the auditor will ask to see". Missing facts are left as `[TO COMPLETE: question]`, never invented.
- **Where are we:** `py assistant.py next velmora` lists the steps, then what is done, what is blocked and who can unblock it, and the next 3 actions.
- **Readiness Sprint:** every proposal now opens with a 2-week fixed-price starter (what applies, readiness score, top 10 actions, the customer questionnaire filled, a debrief), fully credited against the full project if signed within 60 days. The full project comes second.
- **Email and domain check:** `py assistant.py domain velmora example.com` reads public DNS and the public website only: SPF, DMARC, common DKIM selectors, MTA-STS, TLS version, certificate expiry, security.txt. Each result says what to do and which ISO 27001 controls it supports, and a dated JSON goes to `checks/` as proof. It refuses any domain not listed under `authorised_domains` in the client's workspace.json with the reference of their written authorisation. No scanning, nothing installed (Windows nslookup and Python's ssl).
- **Incident mode:** in the dashboard's Deadlines section, enter the detection time and tick what is true (personal data, major, exploited flaw). Each authority shows its due time, and "Prepare report" opens a draft with what that authority asks for, to copy, email or take to the official page (CNIL, CERT-FR, ICO). Nothing is sent by the tool.
- **Presentation mode:** open a dashboard with `#only=glance` (or `profile`, `deadlines`…) to show one section alone, for a meeting or a screenshot.
- **Dashboard video:** `py tests/make_dashboard_video.py en|fr` films each section of the demo dashboard with headless Edge and adds an AI voice-over (edge-tts): `docs/dashboard_demo.mp4`, `docs/dashboard_demo_fr.mp4`.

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
- **One-page dashboard** (`output/dashboard.html`): client profile and engagement steps, a written summary, readiness and overdue actions, charts (readiness rings per regulation, status donut, progress over time, action-plan staircase, actions per owner, supplier risk waterfall and heat map, AI Act categories), ISO 27001 and ISO 42001 status by theme, NIS2 / DORA / SOC 2 / GDPR coverage derived from the same evidence, suppliers, questionnaires, a filterable action plan and a searchable evidence register.
- **Progress over time:** each dashboard run saves a snapshot in `history.csv`; from the second report the dashboard draws the readiness line.
- A single offline HTML file (no external scripts or fonts), so it can be emailed to a client or printed to PDF. Light and dark themes, gentle motion (off when printing or for reduced-motion users); each status has its own colour, checked for colour-blind readers.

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

## AI agent register and risk checks

```
py assistant.py agents brightlane init          # ai_agents.csv (one row per agent) and an agents/ folder
py assistant.py agents brightlane 2027-01-15    # add --fr for French
```

The register records who created each agent, who is responsible for it, who can use it, what it can access and whether it is approved. The client exports the agents' instructions and MCP configuration files into `agents/`, and the command checks:

- access: public or company-wide agents, and rights to change, send, delete or run commands with no written reason;
- data leak path: an agent that reads outside content, sees private data and can send it out with no human check, because a hidden instruction in an email could then leak that data;
- files: passwords, keys and personal data written in instructions, and invisible characters that can hide instructions;
- MCP connections: secrets in the configuration, unencrypted addresses, no visible authentication, packages installed without a fixed version;
- ownership: unused for 90 days, creator gone, nobody responsible, refused but still used;
- gaps: configuration files and connections that nobody declared.

Each finding gives a severity, an action and its reference in the OWASP Top 10 for Agentic Applications 2026 (or the 2025 list for LLM applications), ISO/IEC 42001 and ISO/IEC 27001. The ISO mapping is my own reading. The command also drafts the questions to send to each owner. A blank answer is reported as unknown and added to those questions. Reports name the file and line of a secret and never copy it.

Limits: it reads what the client declares and exports, and does not scan their systems. An agent that nobody mentions and that left no file stays invisible. The file checks use text patterns, so they can miss a secret or flag a harmless line.

Demo on Brightlane AI (fictional): 8 agents and 17 findings (9 high, 8 medium). One agent is clean, and one has four unanswered questions. See [the report](workspaces/brightlane/output/agents_report.md).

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
| French (10 questions) | 10/10 |

French questions use `bge-m3` through the local Ollama (`ollama pull bge-m3`). On the same 10 questions, Qwen3-Embedding-0.6B got 9 and the previous multilingual model got 8; that one stays as the fallback when Ollama is off. Ten questions is a small test, so treat it as a comparison between models, not an accuracy guarantee. French answers always land in yellow for review because the English evidence needs a translation check.

## Can you trust the answers?

The worst mistake this tool can make is to say "Yes" to a customer without proof. I tested it on 60 questions per language, including 20 that the client has no evidence for. The first results were bad: it always answered from the closest control. I fixed the matching, then measured again on the half of the questions that the fix never used.

| 30 held-out questions per language | Before | After |
|---|---|---|
| English: drafts marked ready but wrong or unproven | 12 | 2 |
| French: drafts marked ready but wrong or unproven | 8 | 3 |
| English: admits there is no evidence | 1/10 | 9/10 |
| French: admits there is no evidence | 4/10 | 9/10 |

Some mistakes remain, so a person still reads every draft. The tool also refuses a few questions it could have answered (3 of 20 in English, 2 of 20 in French). The method, its limits and every result are in [`tests/trust`](tests/trust/README.md).

GitHub runs this test at every change, along with 157 fast checks of the rules above (`python -m pytest tests`). For French it uses the fallback model, because Ollama is not installed there.

## Security test

In December 2026 I tested what a booby-trapped client file could do to this tool, on a separate copy with the fictional clients. Three weaknesses came out, and all three are fixed:

| What a client's file could do | Severity | Now |
|---|---|---|
| One line in a scan file left the dashboard empty | Low | The page opens and shows the line as text |
| A question starting with `=` ran as a formula when the answers file was opened in Excel | Medium | Excel shows it as text |
| A file path written as a supplier name or an agent's file name brought another client's data into the report or dashboard | Medium | Names that lead outside the client's folder are refused |

A fourth attack, code hidden in a scan file to run in the browser, was already blocked. Each attack was repeated after its fix, and 22 new checks cover the third one.

The first fix for the Excel formula was incomplete. When Excel splits files on semicolons, as is common in France, a formula hidden in the middle of a question still ran. That is fixed too, with 31 new checks. Claude ran this second test by telling Excel which separator to use, on a PC with English settings.

I chose the first attacks and gave every verdict and severity. Claude chose and built the attack on client folders, prepared the test files and wrote the fixes. This is a test of my own project, so it does not replace an independent audit. I did not test writing into another client's folder.

## Questionnaire accuracy

Each test questionnaire records the correct control for every question, so the tool scores itself. Two of the three sets were written as held-out tests and not used to tune anything.

| Question set | Correct control |
|---|---|
| Original 20 questions | 19/20 |
| Held-out set 1 (15) | 13/15 |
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

`maturity` and `supplier` need only Python. The questionnaire commands download the embedding model (about 440 MB) on first use. For French questions, `ollama pull bge-m3` (1.2 GB) is recommended.

## How I work

[`methods/`](methods/README.md) holds my consultant methods in plain words: weekly vulnerability watch, incident procedure, tabletop exercise, secrets model choice, short policies, weekly management report. Each one becomes a module in a later phase.

## Roadmap

See [ROADMAP.md](ROADMAP.md): eight phases chosen from 2027 job requirements and EU deadlines (Cyber Resilience Act, AI Act, DORA, ISO/IEC 42001), and from what existing open-source GRC tools do not cover.

Author: Ahmed Mejbri, Security Engineer (ISO 27001 GRC and infrastructure security).

## How it was built

Built with Claude Code as a coding assistant. The design, GRC method, questionnaire test sets and evaluation are mine. Claude Code drafted the 120 trust-test questions.

## License

[PolyForm Noncommercial 1.0.0](LICENSE.md): free for learning, research and personal use. Commercial use (consulting work for clients, inclusion in a paid product or service) needs my written permission: contact me through [ahmedmejbri.me](https://ahmedmejbri.me).

The framework mappings describe public regulations (NIS2, DORA) and summarise ISO/IEC 27001, ISO/IEC 42001 and SOC 2 in my own words; those standards themselves belong to their publishers.
