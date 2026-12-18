# Exceptions register

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| ISMS-10 | 0.1 | Draft | 2027-01-15 | Security Officer | Management | Internal | ISO 27001 6.1.3, A.5.1 |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

When a rule cannot be met yet, it is not hidden: it is written here with the reason, a compensating measure, who approved it and when it ends. An expired exception is either renewed by management or closed.

| ID | Control | Rule not met | Why | Compensating measure | Owner | Approved by | Approved on | Ends on | State |
|---|---|---|---|---|---|---|---|---|---|
| EX-01 | A.8.5 | MFA on every admin account | Legacy settlement console cannot do MFA until the 2027 upgrade | Access only from the admin VPN, IP allow-list, monthly log review | CTO | CEO | 2026-07-01 | 2027-03-31 | Active |
| EX-02 | A.5.22 | Yearly security review of key suppliers | Sendora has not sent its 2026 SOC 2 report yet | Questionnaire answered, contract clause asks for the report | Security Officer | CEO | 2026-06-15 | 2026-12-31 | Expired |
| EX-03 | A.8.8 | Critical patches within 14 days | Card terminal firmware patched by the vendor only | Terminals on a separate network segment, vendor patch log | IT Lead | CEO | 2026-09-01 | 2027-08-31 | Active |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
