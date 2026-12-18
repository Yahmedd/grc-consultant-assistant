# Business impact analysis

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| BCM-01 | 0.1 | Draft | 2027-01-15 | Security Officer | Management | Internal | ISO 22301 8.2.2, ISO 27001 A.5.30 |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

Each business activity, how long it can stop (MTPD), the recovery target (RTO, always below the MTPD) and the data loss it can accept (RPO). Impacts are scored 1 (minor) to 4 (severe). Figures marked as drafts must be confirmed with each activity owner.

| Tier | ID | Activity | MTPD | RTO | RPO | Financial | Customers | Legal | Reputation | Depends on | Confirmed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | PAY | Payment processing | 4 h | 2 h | 15 min | 4 | 4 | 4 | 4 | AS-01, AS-03, AS-04, AS-05, AS-12, AS-09 | yes |
| T1 | FRD | Fraud monitoring | 4 h | 2 h | 1 h | 3 | 3 | 4 | 3 | AS-01, AS-04, AS-05, AS-08 | yes |
| T2 | SET | Settlement and reconciliation | 24 h | 12 h | 1 h | 4 | 3 | 4 | 2 | AS-01, AS-04, AS-05 | yes |
| T2 | SUP | Customer support | 24 h | 12 h | 24 h | 2 | 3 | 1 | 3 | AS-06, AS-07, AS-12, AS-11 | yes |
| T3 | REG | Regulatory reporting | 3 days | 36 h | 24 h | 1 | 1 | 4 | 2 | AS-01, AS-06, AS-12 | yes |
| T3 | KYC | Customer onboarding (KYC) | 3 days | 36 h | 24 h | 2 | 2 | 3 | 1 | AS-01, AS-04, AS-05 | draft |
| T4 | HR | Payroll and HR | 5 days | 60 h | 24 h | 1 | 1 | 2 | 1 | AS-02, AS-12, AS-10 | draft |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
