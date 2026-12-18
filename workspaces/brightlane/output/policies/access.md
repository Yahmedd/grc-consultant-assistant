# Access control policy

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| POL-02 | 0.1 | Draft | 2026-12-18 | CEO (acting security lead) | Management | Internal | A.5.15, A.5.18, A.8.2, A.8.5 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.
## 1. Principles
Access is given on need to know and least privilege. Every account belongs to one named person.

## 2. Joiners, movers, leavers
- Access is requested by the manager and approved by the system owner.
- On a change of role, access no longer needed is removed within 5 working days.
- On departure, all access is removed on the last day.

## 3. Authentication
- Multi-factor authentication is mandatory for administrators, remote access and cloud consoles (Google Cloud (Belgium region)).
- Passwords: at least 14 characters, no reuse, stored in the company password manager.

## 4. Privileged access
Administrator rights are limited to named people, used only for admin tasks, and logged.

## 5. Reviews
Owners review access every 6 months (every 3 months for administrators) and record what was removed.

## What the auditor will ask to see

| Requirement | Expected proof |
|---|---|
| A.5.15, A.5.18 | Access requests approved by the manager, leaver checklist |
| A.5.18 | Access review every 6 months, signed by system owners |
| A.8.2 | List of admin accounts and who approved them |
| A.8.5 | MFA report from the identity tool |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | CEO (acting security lead) |
| 1.0 | | Approved by management | |
