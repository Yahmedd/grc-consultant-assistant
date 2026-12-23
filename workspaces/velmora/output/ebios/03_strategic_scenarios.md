# EBIOS RM: Strategic scenarios and ecosystem

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| EBIOS-03 | 0.1 | Draft | 2026-12-18 | Security Officer | Management | Internal | EBIOS RM workshop 3, ISO 27001 A.5.19-A.5.22, DORA Art. 28 |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

The attacker rarely comes in through the front door: suppliers, partners and tools are often easier. Each stakeholder is scored 1 to 4: how much the company depends on it, how far it reaches into the systems, how mature its security is, and how much it can be trusted. Threat level = (dependency × penetration) ÷ (maturity × trust). From 2: danger zone; from 1: under control; below 1: watch.

## Ecosystem map

| Stakeholder | Category | Dependency | Penetration | Maturity | Trust | Threat | Zone | Status |
|---|---|---|---|---|---|---|---|---|
| ⚠ **Nimbus Hosting** | Supplier | 4 | 3 | 2 | 2 | 3 | Danger: act now | [TO CONFIRM in workshop] |
| ⚠ **Clarivo HR** | Supplier | 4 | 3 | 2 | 2 | 3 | Danger: act now | [TO CONFIRM in workshop] |
| ⚠ **Merchants connected by API** | Customer | 3 | 3 | 2 | 2 | 2.25 | Danger: act now | [TO CONFIRM in workshop] |
| Amazon | Cloud or technology vendor | 4 | 3 | 3 | 3 | 1.33 | Control: keep under watch | [TO CONFIRM in workshop] |
| OVHcloud | Cloud or technology vendor | 4 | 3 | 3 | 3 | 1.33 | Control: keep under watch | [TO CONFIRM in workshop] |
| Partner bank | Financial partner | 4 | 3 | 3 | 3 | 1.33 | Control: keep under watch | [TO CONFIRM in workshop] |
| Sendora | Supplier | 3 | 2 | 3 | 3 | 0.67 | Watch: acceptable | [TO CONFIRM in workshop] |
| Brightdesk | Supplier | 3 | 2 | 3 | 3 | 0.67 | Watch: acceptable | [TO CONFIRM in workshop] |
| Fortinet | Cloud or technology vendor | 2 | 3 | 3 | 3 | 0.67 | Watch: acceptable | [TO CONFIRM in workshop] |
| Atlassian | Cloud or technology vendor | 2 | 3 | 3 | 3 | 0.67 | Watch: acceptable | [TO CONFIRM in workshop] |
| Card schemes and acquirer | Financial partner | 4 | 2 | 4 | 3 | 0.67 | Watch: acceptable | [TO CONFIRM in workshop] |
| Microsoft | Cloud or technology vendor | 2 | 2 | 3 | 3 | 0.44 | Watch: acceptable | [TO CONFIRM in workshop] |
| Google | Cloud or technology vendor | 2 | 2 | 3 | 3 | 0.44 | Watch: acceptable | [TO CONFIRM in workshop] |
| Apple | Cloud or technology vendor | 2 | 2 | 3 | 3 | 0.44 | Watch: acceptable | [TO CONFIRM in workshop] |
| VMware | Cloud or technology vendor | 2 | 2 | 3 | 3 | 0.44 | Watch: acceptable | [TO CONFIRM in workshop] |
| Pixelcraft Studio | Supplier | 1 | 1 | 3 | 3 | 0.11 | Watch: acceptable | [TO CONFIRM in workshop] |

Most dangerous: Nimbus Hosting, Clarivo HR, Merchants connected by API.

## Strategic scenarios

| ID | Risk source and objective | Scenario | Through | Feared events | Severity | Status |
|---|---|---|---|---|---|---|
| SS1 | SR1 Organised cybercrime group | The group reaches the card data through a hosting supplier or an exposed remote access, then copies it out | Nimbus Hosting, Amazon, OVHcloud, direct attack | FE2 | G4 | [TO CONFIRM in workshop] |
| SS2 | SR2 Organised cybercrime group | The group gets in through an unpatched internet-facing device, then encrypts the payment systems and their backups | Amazon, OVHcloud, direct attack | FE1 | G4 | [TO CONFIRM in workshop] |
| SS3 | SR3 Fraud ring with an inside helper | The fraud ring recruits or tricks an employee to change payment orders and switch off fraud rules | direct attack | FE3, FE5 | G4 | [TO CONFIRM in workshop] |
| SS4 | SR4 Malicious or bribed employee | An employee exports customer identity data and sells it | direct attack | FE4 | G4 | [TO CONFIRM in workshop] |

## Ecosystem security measures

For each stakeholder in the danger zone, measures that lower its threat level (raise maturity or trust, or reduce penetration).

| Stakeholder | Measure | ISO 27001 Annex A |
|---|---|---|
| Nimbus Hosting | Security clauses, audit right and a yearly review for key suppliers; Multi-factor login on every remote, admin and cloud account | A.5.19, A.5.20, A.5.22, A.8.5, A.5.17 |
| Clarivo HR | Security clauses, audit right and a yearly review for key suppliers; Multi-factor login on every remote, admin and cloud account | A.5.19, A.5.20, A.5.22, A.8.5, A.5.17 |
| Merchants connected by API | Least privilege and an access review every quarter; Central logs of access to sensitive data and systems, with alerts | A.5.15, A.5.18, A.8.2, A.8.15, A.8.16 |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
