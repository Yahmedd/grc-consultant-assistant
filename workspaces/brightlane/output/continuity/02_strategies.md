# Continuity strategies

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| BCM-02 | 0.1 | Draft | 2027-01-15 | CEO (acting security lead) | Management | Internal | ISO 22301 8.3 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

The recovery approach follows how long each activity can stop. Faster recovery costs more, so it is kept for the activities that need it.

| Tier | Can stop for | Activities | Strategy |
|---|---|---|---|
| T2 | ≤ 24 h | Customer-facing service (app and API), Customer support | Warm standby: environment rebuilt from code and recent backups in under a day, restore tested every quarter |
| T3 | ≤ 72 h | Model training and release | Restore from backups into a new environment, restore tested once a year |
| T4 | > 72 h | Billing and invoicing, Product development, Payroll and HR | Manual workaround, restore when convenient |

## Gaps to close

| Item | Gap |
|---|---|
| SVC | Draft figures: confirm them with the activity owner in the BIA workshop |
| SUP | Draft figures: confirm them with the activity owner in the BIA workshop |
| MOD | Draft figures: confirm them with the activity owner in the BIA workshop |
| BIL | Draft figures: confirm them with the activity owner in the BIA workshop |
| DEV | Draft figures: confirm them with the activity owner in the BIA workshop |
| HR | Draft figures: confirm them with the activity owner in the BIA workshop |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | CEO (acting security lead) |
| 1.0 | | Approved by management | |
