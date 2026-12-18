# Business impact analysis

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| BCM-01 | 0.1 | Draft | 2027-01-15 | CEO (acting security lead) | Management | Internal | ISO 22301 8.2.2, ISO 27001 A.5.30 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

Each business activity, how long it can stop (MTPD), the recovery target (RTO, always below the MTPD) and the data loss it can accept (RPO). Impacts are scored 1 (minor) to 4 (severe). Figures marked as drafts must be confirmed with each activity owner.

| Tier | ID | Activity | MTPD | RTO | RPO | Financial | Customers | Legal | Reputation | Depends on | Confirmed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T2 | SVC | Customer-facing service (app and API) | 8 h | 4 h | 1 h | 4 | 4 | 2 | 4 | AS-01, AS-03, AS-06, AS-07 | draft |
| T2 | SUP | Customer support | 24 h | 12 h | 24 h | 2 | 3 | 1 | 3 | AS-04, AS-05, AS-07 | draft |
| T3 | MOD | Model training and release | 3 days | 36 h | 24 h | 2 | 2 | 1 | 1 | AS-03, AS-06, AS-07 | draft |
| T4 | BIL | Billing and invoicing | 5 days | 60 h | 24 h | 3 | 1 | 2 | 1 | AS-01, AS-04 | draft |
| T4 | DEV | Product development | 5 days | 60 h | 4 h | 2 | 1 | 1 | 1 | AS-03, AS-05, AS-07 | draft |
| T4 | HR | Payroll and HR | 5 days | 60 h | 24 h | 1 | 1 | 2 | 1 | AS-02, AS-07 | draft |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | CEO (acting security lead) |
| 1.0 | | Approved by management | |
