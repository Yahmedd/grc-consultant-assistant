# EBIOS RM: Scope and security baseline

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| EBIOS-01 | 0.1 | Draft | 2026-12-18 | Security Officer | Management | Internal | EBIOS RM workshop 1, ISO 27001 4.3, 6.1.2, PCI DSS |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

EBIOS Risk Manager is the risk analysis method published by ANSSI, the French national cybersecurity agency. It works in five workshops: what we must protect and how well it is protected today (1), who would attack and why (2), which paths through partners and suppliers they would take (3), how the attack would unfold step by step (4), and what we decide to do about each risk (5). Its result serves as the ISO 27001 risk assessment (clauses 6.1.2 and 8.2).

This is a draft built from the client's files. Every value marked [TO CONFIRM in workshop] is a proposal to discuss with the people concerned; the analysis becomes final once the workshops have confirmed it and management has signed the residual risks.

## Missions

- Move customers' money safely and on time
- Keep the payment licence and the partner bank's trust
- Detect and stop fraud before customers lose money

## Business values and supporting assets

The business values are the activities from the BIA and the information the company lives on. The supporting assets come from assets.csv.

| ID | Kind | Business value | Owner | Supporting assets | Status |
|---|---|---|---|---|---|
| BV-PAY | Process | Payment processing | Head of Payments | AS-01 Customer data; AS-03 Card data; AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud; AS-12 Staff and their know-how; AS-09 Nimbus Hosting | confirmed |
| BV-FRD | Process | Fraud monitoring | Head of Risk | AS-01 Customer data; AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud; AS-08 AI tools in use | confirmed |
| BV-SET | Process | Settlement and reconciliation | CFO | AS-01 Customer data; AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud | confirmed |
| BV-SUP | Process | Customer support | Head of Customer Care | AS-06 Email and collaboration tools; AS-07 Laptops and phones; AS-12 Staff and their know-how; AS-11 Sendora | confirmed |
| BV-REG | Process | Regulatory reporting | Head of Compliance | AS-01 Customer data; AS-06 Email and collaboration tools; AS-12 Staff and their know-how | confirmed |
| BV-KYC | Process | Customer onboarding (KYC) | Head of Compliance | AS-01 Customer data; AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud | [TO CONFIRM in workshop] |
| BV-HR | Process | Payroll and HR | HR Manager | AS-02 Staff and HR data; AS-12 Staff and their know-how; AS-10 Clarivo HR | [TO CONFIRM in workshop] |
| BV-CARD | Information | Card and payment data | Security Officer | AS-03 Card data; AS-01 Customer data; AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud | [TO CONFIRM in workshop] |
| BV-CUST | Information | Customer identity data (KYC) | Security Officer | AS-01 Customer data; AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud | [TO CONFIRM in workshop] |
| BV-RULES | Information | Fraud detection rules and scores | Security Officer | AS-08 AI tools in use; AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud | [TO CONFIRM in workshop] |

## Feared events

Severity starts from the sector template, then takes the highest of the BIA impact for that activity and the impact of the matching risk in the ISMS register.

| ID | Business value | Criterion | Feared event | Impacts | Severity | Based on | Status |
|---|---|---|---|---|---|---|---|
| FE1 | BV-PAY | Availability | Payment processing stopped beyond the downtime the business can bear | Payments blocked, penalties from the partner bank, regulator asks questions | G4 | template 4, BIA PAY 4, ISMS risk R01 4 | [TO CONFIRM in workshop] |
| FE2 | BV-CARD | Confidentiality | Card data stolen and resold | Card reissue costs, scheme fines, loss of PCI compliance | G4 | template 4, ISMS risk R03 4 | [TO CONFIRM in workshop] |
| FE3 | BV-PAY | Integrity | Payment orders changed or created to divert money | Direct financial loss, customer complaints, report to the regulator | G4 | template 4, BIA PAY 4, ISMS risk R07 4 | [TO CONFIRM in workshop] |
| FE4 | BV-CUST | Confidentiality | Customer identity data leaked | GDPR notification, identity fraud against customers, loss of trust | G4 | template 3, ISMS risk R04 4 | [TO CONFIRM in workshop] |
| FE5 | BV-RULES | Integrity | Fraud rules switched off or tampered with | Fraud goes through unseen for days | G4 | template 3, ISMS risk R07 4 | [TO CONFIRM in workshop] |
| FE6 | BV-REG | Integrity | Regulatory report filed late or wrong | Formal notice or sanction from the supervisor | G4 | template 2, BIA REG 4, ISMS risk R10 4 | [TO CONFIRM in workshop] |

### Severity scale

| Level | Meaning |
|---|---|
| G1 | Minor: absorbed in the normal course of work |
| G2 | Significant: visible to some customers, fixed in days |
| G3 | Serious: lasting harm to customers, money or compliance |
| G4 | Critical: threatens the licence, the main contracts or the company itself |

## Security baseline

Rules the company must already meet: GDPR, DORA, PCI DSS v4.0.1, AI Act, ISO 27001, SOC 2.

Status of ISO 27001 from the register (gap analysis and evidence). Score: proven 100%, in place 75%, written 50%, under way 25%.

| Theme | Applicable | Proven | In place or written | Under way | Not started | % |
|---|---|---|---|---|---|---|
| A.5 Organisational | 32 | 29 | 0 | 3 | 0 | 93 |
| A.6 People | 6 | 5 | 0 | 1 | 0 | 88 |
| A.7 Physical | 8 | 8 | 0 | 0 | 0 | 100 |
| A.8 Technological | 27 | 24 | 0 | 2 | 1 | 91 |

### Gaps in the baseline

| ID | Requirement | Status |
|---|---|---|
| A.5.23 | Security of cloud services used by the company | in progress |
| A.5.28 | Keeping evidence after an incident | in progress |
| A.5.30 | IT ready to keep the business running after a disruption | in progress |
| A.6.3 | Security awareness and training for staff | in progress |
| A.8.14 | Redundant systems to avoid a single point of failure | in progress |
| A.8.28 | Writing secure code | not started |
| A.8.11 | Hiding or anonymising sensitive data (masking) | in progress |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
