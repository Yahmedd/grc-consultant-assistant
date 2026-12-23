# EBIOS RM: Operational scenarios

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| EBIOS-04 | 0.1 | Draft | 2026-12-18 | Security Officer | Management | Internal | EBIOS RM workshop 4, ISO 27001 6.1.2 d, A.5.7 |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

How each strategic scenario would play out technically, in four phases: learn about the target, get in, find what matters, act on it. Each step is mapped to MITRE ATT&CK techniques (attack.mitre.org), so the security team can check its detection against them.

Vulnerability scan of 2026-12-18: 5 flaw(s) that attackers use now are open on the client's own hosts. The likelihood of the scenarios that start with a known flaw is raised by two levels, as in the ISMS risk register.

## Likelihood scale

| Level | Meaning |
|---|---|
| V1 | Unlikely: needs rare skills and luck |
| V2 | Plausible: possible for a motivated attacker |
| V3 | Likely: seen often against similar companies |
| V4 | Near certain: the path is open today |

## Summary

| ID | Strategic scenario | Template | Likelihood | Raised because | ISMS risks | Status |
|---|---|---|---|---|---|---|
| OS1 | SS1 The group reaches the card data through a hosting supplier or an exposed remote access, then copies it out | V2 | V4 | scan 2026-12-18: 5 exploited flaw(s) on own hosts | R03, R06 | [TO CONFIRM in workshop] |
| OS2 | SS2 The group gets in through an unpatched internet-facing device, then encrypts the payment systems and their backups | V3 | V4 | scan 2026-12-18: 5 exploited flaw(s) on own hosts | R08, R01, R09 | [TO CONFIRM in workshop] |
| OS3 | SS3 The fraud ring recruits or tricks an employee to change payment orders and switch off fraud rules | V2 | V2 | - | R02, R07 | [TO CONFIRM in workshop] |
| OS4 | SS4 An employee exports customer identity data and sells it | V2 | V2 | - | R04, R07 | [TO CONFIRM in workshop] |

## OS1: The group reaches the card data through a hosting supplier or an exposed remote access, then copies it out

| # | Phase | Attacker action | ATT&CK |
|---|---|---|---|
| 1 | Know | Map staff, suppliers and exposed services from public sources | T1593, T1589 |
| 2 | Get in | Phish a supplier administrator or abuse an exposed remote access | T1566, T1199, T1133 |
| 3 | Find | Look for the databases and files that hold card data | T1083, T1213 |
| 4 | Exploit | Copy the card data out in small batches | T1041, T1567 |

## OS2: The group gets in through an unpatched internet-facing device, then encrypts the payment systems and their backups

| # | Phase | Attacker action | ATT&CK |
|---|---|---|---|
| 1 | Know | Scan the internet for the VPN gateway and the public wiki | T1595 |
| 2 | Get in | Exploit a known flaw in the internet-facing device | T1190, T1133 |
| 3 | Find | Raise privileges and locate servers and backups | T1068, T1087 |
| 4 | Exploit | Delete backups, then encrypt the payment systems | T1490, T1486 |

## OS3: The fraud ring recruits or tricks an employee to change payment orders and switch off fraud rules

| # | Phase | Attacker action | ATT&CK |
|---|---|---|---|
| 1 | Know | Identify payment operations staff and their habits | T1589 |
| 2 | Get in | Use a bribed insider or a phished account with valid credentials | T1078, T1566 |
| 3 | Find | Reach the payment back office and the fraud rule settings | T1213 |
| 4 | Exploit | Change beneficiary details and switch off the rules that would catch it | T1565.001, T1657 |

## OS4: An employee exports customer identity data and sells it

| # | Phase | Attacker action | ATT&CK |
|---|---|---|---|
| 1 | Get in | Use their own legitimate access | T1078 |
| 2 | Find | Query the customer database beyond what the job needs | T1213 |
| 3 | Exploit | Send the export to a personal cloud storage | T1567.002 |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
