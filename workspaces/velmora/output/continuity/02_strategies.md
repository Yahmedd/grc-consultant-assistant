# Continuity strategies

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| BCM-02 | 0.1 | Draft | 2027-01-15 | Security Officer | Management | Internal | ISO 22301 8.3, DORA Art. 11 |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

The recovery approach follows how long each activity can stop. Faster recovery costs more, so it is kept for the activities that need it.

| Tier | Can stop for | Activities | Strategy |
|---|---|---|---|
| T1 | ≤ 4 h | Payment processing, Fraud monitoring | Standby that takes over within hours: a second site or region kept in sync, failover tested twice a year, plus the manual workaround |
| T2 | ≤ 24 h | Settlement and reconciliation, Customer support | Warm standby: environment rebuilt from code and recent backups in under a day, restore tested every quarter |
| T3 | ≤ 72 h | Regulatory reporting, Customer onboarding (KYC) | Restore from backups into a new environment, restore tested once a year |
| T4 | > 72 h | Payroll and HR | Manual workaround, restore when convenient |

## Gaps to close

| Item | Gap |
|---|---|
| KYC | Draft figures: confirm them with the activity owner in the BIA workshop |
| HR | Draft figures: confirm them with the activity owner in the BIA workshop |
| AS-01 | Customer data: data loss limited to 15 min needs continuous replication, not only nightly backups |
| AS-03 | Card data: data loss limited to 15 min needs continuous replication, not only nightly backups |
| AS-04 | Hosting: AWS (Paris region): data loss limited to 15 min needs continuous replication, not only nightly backups |
| AS-05 | Hosting: OVHcloud: data loss limited to 15 min needs continuous replication, not only nightly backups |
| AS-09 | Nimbus Hosting must be back within 2 h: put that recovery time and a tested exit plan in the contract |
| AS-11 | Sendora must be back within 12 h: put that recovery time and a tested exit plan in the contract |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
