# EBIOS RM: Risk treatment

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| EBIOS-05 | 0.1 | Draft | 2026-12-18 | CEO (acting security lead) | Management | Internal | EBIOS RM workshop 5, ISO 27001 6.1.3, 8.3 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

Each operational scenario becomes a risk, placed by severity (G) and likelihood (V). Rule used here: unacceptable when severity 4 meets likelihood 3 or more, or severity 3 or more meets likelihood 4; to reduce when severity × likelihood is 6 or more; otherwise acceptable. Management confirms this rule with the risk appetite.

Levels before and after treatment, due dates and owners: [TO CONFIRM in workshop].

## Risk map before treatment

| Severity \ Likelihood | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 |   | RS1, RS3 | RS4 | RS2 |
| G3 |   |   |   |   |
| G2 |   |   |   |   |
| G1 |   |   |   |   |

## Risk map after treatment

| Severity \ Likelihood | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 | RS1, RS4 |   |   |   |
| G3 | RS3 | RS2 |   |   |
| G2 |   |   |   |   |
| G1 |   |   |   |   |

## Risks

| ID | Scenario | Before | Measures to add | After | ISMS risks |
|---|---|---|---|---|---|
| RS1 | The competitor steals the model weights through a stolen cloud or code-repository account | G4 V2 Reduce | M01, M02, M03, M04 | G4 V1 Acceptable | R02, R05 |
| RS2 | The group exploits a flaw in an internet-facing service, copies data, then threatens to publish it | G4 V4 Unacceptable | M01, M03, M06, M07 | G3 V2 Reduce | R08, R01, R04 |
| RS3 | The attacker plants malicious code through the build pipeline or a poisoned open-source model, which reaches customers | G4 V2 Reduce | M02, M05, M08 | G3 V1 Acceptable | R12, R06 |
| RS4 | A departing employee copies models and code to a personal account | G4 V3 Unacceptable | M04, M05, M09, M10 | G4 V1 Acceptable | R07 |

## Treatment plan

Measures already proven in the register are kept as they are; the others get a due date (90 days when they treat several risks, 180 otherwise). Patching follows the deadline of the scan or threat watch when attackers already use an open flaw.

| ID | Measure | ISO 27001 Annex A | Treats | Status | Due | Owner |
|---|---|---|---|---|---|---|
| M01 | Multi-factor login on every remote, admin and cloud account | A.8.5 Strong login methods (MFA, passwords, keys); A.5.17 Protecting login secrets (passwords, keys, tokens) | RS1, RS2 | Under way | 2027-03-18 | CEO (acting security lead) |
| M02 | Secrets kept out of code, short-lived tokens, secret scanning | A.5.17 Protecting login secrets (passwords, keys, tokens); A.8.4 Controlling access to source code | RS1, RS3 | Under way | 2027-03-18 | CEO (acting security lead) |
| M03 | Cloud storage private by default and configuration checked automatically | A.8.9 Secure, documented system configurations; A.5.23 Security of cloud services used by the company | RS1, RS2 | Under way | 2027-03-18 | CEO (acting security lead) |
| M04 | Central logs of access to sensitive data and systems, with alerts | A.8.15 Recording events in logs; A.8.16 Watching systems and networks for unusual activity | RS1, RS4 | Under way | 2027-03-18 | CEO (acting security lead) |
| M05 | Least privilege and an access review every quarter | A.5.15 Rules for who can access what, based on need; A.5.18 Granting, reviewing and removing access rights; A.8.2 Limiting and controlling admin rights | RS3, RS4 | Under way | 2027-03-18 | CEO (acting security lead) |
| M06 | Patch internet-facing systems within the threat-watch deadline and scan every week | A.8.8 Finding and fixing technical vulnerabilities (patching); A.8.19 Controlling software installed on production systems | RS2 | Proven on paper, but exploited flaws are open: fix them | 2026-12-21 | CEO (acting security lead) |
| M07 | Offline, unchangeable backups with a restore tested each quarter | A.8.13 Backups and restore tests; A.5.30 IT ready to keep the business running after a disruption | RS2 | Under way | 2027-06-16 | CEO (acting security lead) |
| M08 | Signed builds; dependencies and outside models checked before release; protected branches | A.8.28 Writing secure code; A.8.32 Controlling changes to systems; A.5.21 Security of the hardware and software supply chain | RS3 | Under way | 2027-06-16 | CEO (acting security lead) |
| M09 | Leaver process: access removed the same day, equipment returned | A.5.11 Getting company assets back when people leave; A.6.5 Security duties that continue after someone leaves or changes role; A.5.18 Granting, reviewing and removing access rights | RS4 | Under way | 2027-06-16 | CEO (acting security lead) |
| M10 | Block uploads to personal cloud storage and alert on large exports | A.8.12 Preventing data leaks; A.8.16 Watching systems and networks for unusual activity | RS4 | Under way | 2027-06-16 | CEO (acting security lead) |

## Residual risks

What remains once the plan is done. Each residual risk has an owner who accepts it in writing, or asks for more measures.

| ID | Residual risk | Level | Owner | Accepted by (name, date) |
|---|---|---|---|---|
| RS1 | The competitor steals the model weights through a stolen cloud or code-repository account | G4 V1 Acceptable [TO CONFIRM in workshop] | CEO (acting security lead) |  |
| RS2 | The group exploits a flaw in an internet-facing service, copies data, then threatens to publish it | G3 V2 Reduce [TO CONFIRM in workshop] | CEO (acting security lead) |  |
| RS3 | The attacker plants malicious code through the build pipeline or a poisoned open-source model, which reaches customers | G3 V1 Acceptable [TO CONFIRM in workshop] | CEO (acting security lead) |  |
| RS4 | A departing employee copies models and code to a personal account | G4 V1 Acceptable [TO CONFIRM in workshop] | CEO (acting security lead) |  |

The same risks appear in the ISMS risk register (column ISMS risks). Keep both in step: the register is the day-to-day list, this analysis explains why.

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | CEO (acting security lead) |
| 1.0 | | Approved by management | |
