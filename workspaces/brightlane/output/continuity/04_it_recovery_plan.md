# IT disaster recovery plan

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| BCM-04 | 0.1 | Draft | 2027-01-15 | CEO (acting security lead) | Management | Internal | ISO 27001 A.5.30, A.8.13, A.8.14 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

Systems and suppliers in the order they must come back, set by the strictest activity that needs them.

| # | System | Back within | Data loss accepted | Needed by | Last restore test |
|---|---|---|---|---|---|
| 1 | AS-01 Customer data | 4 h | 1 h | Customer-facing service (app and API), Billing and invoicing | [TO COMPLETE] |
| 2 | AS-03 Hosting: Google Cloud (Belgium region) | 4 h | 1 h | Customer-facing service (app and API), Model training and release, Product development | [TO COMPLETE] |
| 3 | AS-06 AI tools in use | 4 h | 1 h | Customer-facing service (app and API), Model training and release | [TO COMPLETE] |
| 4 | AS-05 Laptops and phones | 12 h | 4 h | Customer support, Product development | [TO COMPLETE] |
| 5 | AS-04 Email and collaboration tools | 12 h | 24 h | Customer support, Billing and invoicing | [TO COMPLETE] |
| 6 | AS-02 Staff and HR data | 60 h | 24 h | Payroll and HR | [TO COMPLETE] |

## Backups

- Three copies, on two kinds of storage, one of them offline or immutable so ransomware cannot reach it
- Backup frequency set by the data loss accepted in the table above
- A restore test at least as often as the tier strategy says, with its date and duration recorded

## Recovery steps for each system

1. Confirm the cause is contained (no restore onto an infected environment)
2. Rebuild or fail over to the standby environment
3. Restore data from the last good copy and check it
4. Test with the activity owner before opening to users
5. Record times in the decision log: compare with the target

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | CEO (acting security lead) |
| 1.0 | | Approved by management | |
