# Business continuity plan

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| BCM-03 | 0.1 | Draft | 2027-01-15 | CEO (acting security lead) | Management | Internal | ISO 22301 8.4, ISO 27001 A.5.29 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

## 1. When to activate the plan

- A tier 1 activity has been stopped for more than one hour, or will clearly stay down beyond its recovery target
- Loss of a site, a hosting region or a key supplier
- A cyberattack is declared under the incident procedure (POL-03)
The crisis lead decides, after a call with the crisis cell (BCM-05). The decision and its time go in the decision log.

## 2. Recovery order

| Tier | Activity | Back within | Data loss accepted | Degraded mode | Owner | Minimum staff |
|---|---|---|---|---|---|---|
| T2 | Customer-facing service (app and API) | 4 h | 1 h | Status page, read-only mode if possible, and proactive messages to key customers | CEO (acting security lead) | [TO COMPLETE] |
| T2 | Customer support | 12 h | 24 h | Shared mailbox and prepared replies | CEO (acting security lead) | [TO COMPLETE] |
| T3 | Model training and release | 36 h | 24 h | Keep serving the last released model; freeze new releases | CEO (acting security lead) | [TO COMPLETE] |
| T4 | Billing and invoicing | 60 h | 24 h | Invoice late from the subscription export | CEO (acting security lead) | [TO COMPLETE] |
| T4 | Product development | 60 h | 4 h | Work from local copies; no release until the pipeline is back | CEO (acting security lead) | [TO COMPLETE] |
| T4 | Payroll and HR | 60 h | 24 h | Repeat last month's payroll and correct it the month after | CEO (acting security lead) | [TO COMPLETE] |

## 3. Who must be told, and by when

Staff first, then customers and partners affected, then the authorities below when the event is also a reportable incident.

| Framework | Who | What | Deadline |
|---|---|---|---|
| GDPR | CNIL | Personal data breach notification | 3 days |
| GDPR | People affected | Tell the people affected | Without undue delay if the risk to them is high |
| AI Act | national market surveillance authority (to confirm) | Serious incident on a high-risk AI system | 15 days |
| Contracts | Customers and insurer | Check contract and insurance deadlines | Customer notification clauses, cyber insurance policy |

## 4. Back to normal

- Every activity is back within its target, data is checked against the last good copy, and the crisis lead closes the crisis
- A review within 10 working days: what worked, what did not, and the corrective actions (ISMS-09)

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | CEO (acting security lead) |
| 1.0 | | Approved by management | |
