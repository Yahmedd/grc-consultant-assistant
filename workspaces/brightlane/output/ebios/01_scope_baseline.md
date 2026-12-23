# EBIOS RM: Scope and security baseline

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| EBIOS-01 | 0.1 | Draft | 2026-12-18 | CEO (acting security lead) | Management | Internal | EBIOS RM workshop 1, ISO 27001 4.3, 6.1.2 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

EBIOS Risk Manager is the risk analysis method published by ANSSI, the French national cybersecurity agency. It works in five workshops: what we must protect and how well it is protected today (1), who would attack and why (2), which paths through partners and suppliers they would take (3), how the attack would unfold step by step (4), and what we decide to do about each risk (5). Its result serves as the ISO 27001 risk assessment (clauses 6.1.2 and 8.2).

This is a draft built from the client's files. Every value marked [TO CONFIRM in workshop] is a proposal to discuss with the people concerned; the analysis becomes final once the workshops have confirmed it and management has signed the residual risks.

## Missions

- Deliver a reliable AI service to business customers
- Keep customer data and trained models confidential
- Ship product updates that customers can trust

## Business values and supporting assets

The business values are the activities from the BIA and the information the company lives on. The supporting assets come from assets.csv.

| ID | Kind | Business value | Owner | Supporting assets | Status |
|---|---|---|---|---|---|
| BV-SVC | Process | Customer-facing service (app and API) | CEO (acting security lead) | AS-01 Customer data; AS-03 Hosting: Google Cloud (Belgium region); AS-06 AI tools in use; AS-07 Staff and their know-how | [TO CONFIRM in workshop] |
| BV-SUP | Process | Customer support | CEO (acting security lead) | AS-04 Email and collaboration tools; AS-05 Laptops and phones; AS-07 Staff and their know-how | [TO CONFIRM in workshop] |
| BV-MOD | Process | Model training and release | CEO (acting security lead) | AS-03 Hosting: Google Cloud (Belgium region); AS-06 AI tools in use; AS-07 Staff and their know-how | [TO CONFIRM in workshop] |
| BV-BIL | Process | Billing and invoicing | CEO (acting security lead) | AS-01 Customer data; AS-04 Email and collaboration tools | [TO CONFIRM in workshop] |
| BV-DEV | Process | Product development | CEO (acting security lead) | AS-03 Hosting: Google Cloud (Belgium region); AS-05 Laptops and phones; AS-07 Staff and their know-how | [TO CONFIRM in workshop] |
| BV-HR | Process | Payroll and HR | CEO (acting security lead) | AS-02 Staff and HR data; AS-07 Staff and their know-how | [TO CONFIRM in workshop] |
| BV-MODEL | Information | Trained models and their weights | CEO (acting security lead) | AS-06 AI tools in use; AS-03 Hosting: Google Cloud (Belgium region) | [TO CONFIRM in workshop] |
| BV-DATA | Information | Customer data and training data | CEO (acting security lead) | AS-01 Customer data; AS-03 Hosting: Google Cloud (Belgium region) | [TO CONFIRM in workshop] |
| BV-CODE | Information | Source code and release pipeline | CEO (acting security lead) | AS-03 Hosting: Google Cloud (Belgium region); AS-05 Laptops and phones | [TO CONFIRM in workshop] |

## Feared events

Severity starts from the sector template, then takes the highest of the BIA impact for that activity and the impact of the matching risk in the ISMS register.

| ID | Business value | Criterion | Feared event | Impacts | Severity | Based on | Status |
|---|---|---|---|---|---|---|---|
| FE1 | BV-SVC | Availability | Service and API down for customers | Contract penalties, churn of key accounts | G4 | template 3, BIA SVC 4, ISMS risk R01 4 | [TO CONFIRM in workshop] |
| FE2 | BV-MODEL | Confidentiality | Trained model weights copied by a competitor | Loss of the main competitive edge and of investor confidence | G4 | template 4, ISMS risk R05 4 | [TO CONFIRM in workshop] |
| FE3 | BV-DATA | Confidentiality | Customer data or training data leaked | GDPR notification, enterprise customers leave, legal claims | G4 | template 4, ISMS risk R04 4 | [TO CONFIRM in workshop] |
| FE4 | BV-MODEL | Integrity | Model poisoned or altered, giving customers wrong results | Wrong decisions at customers, liability, AI Act questions | G3 | template 3 | [TO CONFIRM in workshop] |
| FE5 | BV-CODE | Integrity | Malicious code slipped into a release | Customers compromised through our product | G4 | template 4 | [TO CONFIRM in workshop] |
| FE6 | BV-CODE | Confidentiality | Source code stolen | Flaws found faster by attackers, know-how copied | G2 | template 2 | [TO CONFIRM in workshop] |

### Severity scale

| Level | Meaning |
|---|---|
| G1 | Minor: absorbed in the normal course of work |
| G2 | Significant: visible to some customers, fixed in days |
| G3 | Serious: lasting harm to customers, money or compliance |
| G4 | Critical: threatens the licence, the main contracts or the company itself |

## Security baseline

Rules the company must already meet: GDPR, AI Act, ISO 27001, ISO 42001.

Status of ISO 27001 from the register (gap analysis and evidence). Score: proven 100%, in place 75%, written 50%, under way 25%.

| Theme | Applicable | Proven | In place or written | Under way | Not started | % |
|---|---|---|---|---|---|---|
| Clauses 4-10 | 25 | 0 | 4 | 4 | 17 | 13 |
| A.5 Organisational | 37 | 0 | 15 | 3 | 19 | 29 |
| A.6 People | 8 | 1 | 3 | 1 | 3 | 41 |
| A.7 Physical | 7 | 0 | 4 | 1 | 2 | 46 |
| A.8 Technological | 33 | 2 | 15 | 7 | 9 | 42 |

### Gaps in the baseline

| ID | Requirement | Status |
|---|---|---|
| 4.2 | Know who expects what on security (clients, regulators, partners) | in progress |
| 4.3 | Define the scope of the ISMS | in progress |
| 4.4 | Set up and run the ISMS as a working system | not started |
| 6.1.1 | Plan actions for risks and opportunities | not started |
| 6.1.2 | A defined risk assessment method | not started |
| 6.1.3 | Risk treatment and the Statement of Applicability | not started |
| 6.2 | Measurable security objectives | not started |
| 6.3 | Plan changes to the ISMS | not started |
| 7.1 | Resources for security | not started |
| 7.2 | Competence of the people doing security work | in progress |
| 7.3 | Staff know the policy and their role | not started |
| 7.4 | Plan security communication | not started |
| 7.5 | Control documents and records | in progress |
| 8.1 | Plan and control security operations | not started |
| 8.2 | Run risk assessments at planned times | not started |
| 8.3 | Carry out the risk treatment plan | not started |
| 9.1 | Monitor and measure security | not started |
| 9.2 | Internal audit | not started |
| 9.3 | Management review | not started |
| 10.1 | Continual improvement | not started |

…and 46 more in the workbook.

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | CEO (acting security lead) |
| 1.0 | | Approved by management | |
