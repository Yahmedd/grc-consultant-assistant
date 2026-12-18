# Incident response procedure

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| POL-03 | 0.1 | Draft | 2026-12-18 | Security Officer | Management | Internal | A.5.24, A.5.26, A.5.25, A.5.27, A.6.8 |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.
## 1. What to report
Any event that may harm the confidentiality, integrity or availability of information: phishing clicked, lost laptop, unusual access, data sent to the wrong person, outage.

## 2. First hour
1. Report to the security lead by phone and email. Do not delete anything.
2. The security lead records the time of detection and opens an entry in the incident log.
3. Contain: isolate the affected device or account, keep logs.

## 3. Severity
- Low: no data affected, no service impact.
- Medium: limited data or service impact.
- High: personal data affected, customer impact or a service down for more than 4 hours. Management is informed at once.

## 4. Who must be told, and by when
Counted from detection. Check the exact trigger with the security lead.

| Within | Who | What | Note |
|---|---|---|---|
| now | your acquiring bank | PCI DSS: Inform your acquiring bank | If card data is involved: immediately, per card brand rules |
| 24 h | ACPR (and AMF for investment firms) | DORA: Initial notification | 4h after classifying it as major, at the latest 24h after detection |
| 72 h | CNIL | GDPR: Personal data breach notification | Unless the breach is unlikely to result in a risk |
| 4 days | ACPR (and AMF for investment firms) | DORA: Intermediate report | 72h after the initial notification |
| 34 days | ACPR (and AMF for investment firms) | DORA: Final report | 1 month after the last intermediate report |

## 5. After the incident
Within 10 working days: root cause, actions, lessons learned, and an update of the risk register.

## What the auditor will ask to see

| Requirement | Expected proof |
|---|---|
| A.5.24, A.5.26 | Incident log with times, decisions and closure |
| A.5.25 | Classification record for each event (incident or not) |
| A.5.27 | Lessons learnt after each major incident |
| A.6.8 | Proof staff know how to report (training, test) |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
