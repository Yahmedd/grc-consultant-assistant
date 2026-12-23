# EBIOS RM: Risk treatment

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| EBIOS-05 | 0.1 | Draft | 2026-12-18 | Security Officer | Management | Internal | EBIOS RM workshop 5, ISO 27001 6.1.3, 8.3 |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

Each operational scenario becomes a risk, placed by severity (G) and likelihood (V). Rule used here: unacceptable when severity 4 meets likelihood 3 or more, or severity 3 or more meets likelihood 4; to reduce when severity × likelihood is 6 or more; otherwise acceptable. Management confirms this rule with the risk appetite.

Levels before and after treatment, due dates and owners: [TO CONFIRM in workshop].

## Risk map before treatment

| Severity \ Likelihood | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 |   | RS3, RS4 |   | RS1, RS2 |
| G3 |   |   |   |   |
| G2 |   |   |   |   |
| G1 |   |   |   |   |

## Risk map after treatment

| Severity \ Likelihood | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 | RS3, RS4 | RS1 |   |   |
| G3 |   | RS2 |   |   |
| G2 |   |   |   |   |
| G1 |   |   |   |   |

## Risks

| ID | Scenario | Before | Measures to add | After | ISMS risks |
|---|---|---|---|---|---|
| RS1 | The group reaches the card data through a hosting supplier or an exposed remote access, then copies it out | G4 V4 Unacceptable | M01, M02 | G4 V2 Reduce | R03, R06 |
| RS2 | The group gets in through an unpatched internet-facing device, then encrypts the payment systems and their backups | G4 V4 Unacceptable | M01, M02, M03 | G3 V2 Reduce | R08, R01, R09 |
| RS3 | The fraud ring recruits or tricks an employee to change payment orders and switch off fraud rules | G4 V2 Reduce | M04 | G4 V1 Acceptable | R02, R07 |
| RS4 | An employee exports customer identity data and sells it | G4 V2 Reduce | M05, M06 | G4 V1 Acceptable | R04, R07 |

## Treatment plan

Measures already proven in the register are kept as they are; the others get a due date (90 days when they treat several risks, 180 otherwise). Patching follows the deadline of the scan or threat watch when attackers already use an open flaw.

| ID | Measure | ISO 27001 Annex A | Treats | Status | Due | Owner |
|---|---|---|---|---|---|---|
| M01 | Multi-factor login on every remote, admin and cloud account | A.8.5 Strong login methods (MFA, passwords, keys); A.5.17 Protecting login secrets (passwords, keys, tokens) | RS1, RS2 | Under way | 2027-03-18 | Security Officer |
| M02 | Patch internet-facing systems within the threat-watch deadline and scan every week | A.8.8 Finding and fixing technical vulnerabilities (patching); A.8.19 Controlling software installed on production systems | RS1, RS2 | Proven on paper, but exploited flaws are open: fix them | 2026-12-21 | Security Officer |
| M03 | Offline, unchangeable backups with a restore tested each quarter | A.8.13 Backups and restore tests; A.5.30 IT ready to keep the business running after a disruption | RS2 | Under way | 2027-06-16 | Security Officer |
| M04 | Phishing awareness and a one-click report button | A.6.3 Security awareness and training for staff | RS3 | Under way | 2027-06-16 | Security Officer |
| M05 | Block uploads to personal cloud storage and alert on large exports | A.8.12 Preventing data leaks; A.8.16 Watching systems and networks for unusual activity | RS4 | Under way | 2027-06-16 | Security Officer |
| M06 | Leaver process: access removed the same day, equipment returned | A.5.11 Getting company assets back when people leave; A.6.5 Security duties that continue after someone leaves or changes role; A.5.18 Granting, reviewing and removing access rights | RS4 | Under way | 2027-06-16 | Security Officer |
| M07 | Least privilege and an access review every quarter | A.5.15 Rules for who can access what, based on need; A.5.18 Granting, reviewing and removing access rights; A.8.2 Limiting and controlling admin rights | RS3, RS4 | In place (evidenced) | - | Security Officer |
| M08 | Isolate the card data zone and the admin access paths | A.8.22 Separating networks into zones; A.8.20 Securing networks | RS1 | In place (evidenced) | - | Security Officer |
| M09 | Encrypt card and customer data, with keys kept apart | A.8.24 Using encryption and managing keys | RS1 | In place (evidenced) | - | Security Officer |
| M10 | Security clauses, audit right and a yearly review for key suppliers | A.5.19 Managing security risks from suppliers; A.5.20 Security clauses in supplier contracts; A.5.22 Checking suppliers over time and handling changes to their service | RS1 | In place (evidenced) | - | Security Officer |
| M11 | Endpoint detection with alerts handled day and night | A.8.7 Protection against malware; A.8.16 Watching systems and networks for unusual activity | RS2 | In place (evidenced) | - | Security Officer |
| M12 | Two-person approval for payment changes and fraud rule changes | A.5.3 No single person controls a sensitive task end to end; A.8.32 Controlling changes to systems | RS3 | In place (evidenced) | - | Security Officer |
| M13 | Central logs of access to sensitive data and systems, with alerts | A.8.15 Recording events in logs; A.8.16 Watching systems and networks for unusual activity | RS3 | In place (evidenced) | - | Security Officer |

## Residual risks

What remains once the plan is done. Each residual risk has an owner who accepts it in writing, or asks for more measures.

| ID | Residual risk | Level | Owner | Accepted by (name, date) |
|---|---|---|---|---|
| RS1 | The group reaches the card data through a hosting supplier or an exposed remote access, then copies it out | G4 V2 Reduce [TO CONFIRM in workshop] | Security Officer |  |
| RS2 | The group gets in through an unpatched internet-facing device, then encrypts the payment systems and their backups | G3 V2 Reduce [TO CONFIRM in workshop] | Head of Payments |  |
| RS3 | The fraud ring recruits or tricks an employee to change payment orders and switch off fraud rules | G4 V1 Acceptable [TO CONFIRM in workshop] | Head of Payments |  |
| RS4 | An employee exports customer identity data and sells it | G4 V1 Acceptable [TO CONFIRM in workshop] | Security Officer |  |

The same risks appear in the ISMS risk register (column ISMS risks). Keep both in step: the register is the day-to-day list, this analysis explains why.

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
