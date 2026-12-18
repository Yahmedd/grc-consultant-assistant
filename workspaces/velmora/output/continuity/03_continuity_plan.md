# Business continuity plan

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| BCM-03 | 0.1 | Draft | 2027-01-15 | Security Officer | Management | Internal | ISO 22301 8.4, ISO 27001 A.5.29, DORA Art. 11 |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

## 1. When to activate the plan

- A tier 1 activity has been stopped for more than one hour, or will clearly stay down beyond its recovery target
- Loss of a site, a hosting region or a key supplier
- A cyberattack is declared under the incident procedure (POL-03)
The crisis lead decides, after a call with the crisis cell (BCM-05). The decision and its time go in the decision log.

## 2. Recovery order

| Tier | Activity | Back within | Data loss accepted | Degraded mode | Owner | Minimum staff |
|---|---|---|---|---|---|---|
| T1 | Payment processing | 2 h | 15 min | Route payments through the backup path; queue and replay what could not be processed | Head of Payments | 2 payment operators + 1 engineer on call |
| T1 | Fraud monitoring | 2 h | 1 h | Manual review of high-value payments and lower transaction limits until the tool is back | Head of Risk | 1 fraud analyst |
| T2 | Settlement and reconciliation | 12 h | 1 h | Reconcile from bank statements the next morning | CFO | [TO COMPLETE] |
| T2 | Customer support | 12 h | 24 h | Phone line, status page and prepared email replies | Head of Customer Care | [TO COMPLETE] |
| T3 | Regulatory reporting | 36 h | 24 h | Prepare the reports by hand from data exports | Head of Compliance | [TO COMPLETE] |
| T3 | Customer onboarding (KYC) | 36 h | 24 h | Pause new sign-ups and keep a waiting list | Head of Compliance | [TO COMPLETE] |
| T4 | Payroll and HR | 60 h | 24 h | Repeat last month's payroll and correct it the month after | HR Manager | [TO COMPLETE] |

## 3. Who must be told, and by when

Staff first, then customers and partners affected, then the authorities below when the event is also a reportable incident.

| Framework | Who | What | Deadline |
|---|---|---|---|
| GDPR | CNIL | Personal data breach notification | 3 days |
| GDPR | People affected | Tell the people affected | Without undue delay if the risk to them is high |
| DORA | ACPR (and AMF for investment firms) | Initial notification | 24 h |
| DORA | ACPR (and AMF for investment firms) | Intermediate report | 4 days |
| DORA | ACPR (and AMF for investment firms) | Final report | 34 days |
| PCI DSS | your acquiring bank | Inform your acquiring bank | If card data is involved: immediately, per card brand rules |
| Contracts | Customers and insurer | Check contract and insurance deadlines | Customer notification clauses, cyber insurance policy |

## 4. Back to normal

- Every activity is back within its target, data is checked against the last good copy, and the crisis lead closes the crisis
- A review within 10 working days: what worked, what did not, and the corrective actions (ISMS-09)

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
