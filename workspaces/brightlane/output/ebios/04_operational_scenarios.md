# EBIOS RM: Operational scenarios

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| EBIOS-04 | 0.1 | Draft | 2026-12-18 | CEO (acting security lead) | Management | Internal | EBIOS RM workshop 4, ISO 27001 6.1.2 d, A.5.7 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

How each strategic scenario would play out technically, in four phases: learn about the target, get in, find what matters, act on it. Each step is mapped to MITRE ATT&CK techniques (attack.mitre.org), so the security team can check its detection against them.

Vulnerability scan of 2026-12-18: 2 flaw(s) that attackers use now are open on the client's own hosts. The likelihood of the scenarios that start with a known flaw is raised by two levels, as in the ISMS risk register.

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
| OS1 | SS1 The competitor steals the model weights through a stolen cloud or code-repository account | V2 | V2 | - | R02, R05 | [TO CONFIRM in workshop] |
| OS2 | SS2 The group exploits a flaw in an internet-facing service, copies data, then threatens to publish it | V3 | V4 | scan 2026-12-18: 2 exploited flaw(s) on own hosts | R08, R01, R04 | [TO CONFIRM in workshop] |
| OS3 | SS3 The attacker plants malicious code through the build pipeline or a poisoned open-source model, which reaches customers | V2 | V2 | - | R12, R06 | [TO CONFIRM in workshop] |
| OS4 | SS4 A departing employee copies models and code to a personal account | V3 | V3 | - | R07 | [TO CONFIRM in workshop] |

## OS1: The competitor steals the model weights through a stolen cloud or code-repository account

| # | Phase | Attacker action | ATT&CK |
|---|---|---|---|
| 1 | Know | Find engineers and the tools they use from public profiles | T1593, T1589 |
| 2 | Get in | Phish a cloud login or find a secret left in code | T1566, T1552.001 |
| 3 | Find | List storage buckets and code repositories | T1530, T1213.003 |
| 4 | Exploit | Copy the model weights to an outside cloud account | T1537 |

## OS2: The group exploits a flaw in an internet-facing service, copies data, then threatens to publish it

| # | Phase | Attacker action | ATT&CK |
|---|---|---|---|
| 1 | Know | Scan for internet-facing services such as the code platform | T1595 |
| 2 | Get in | Exploit a known flaw in that service | T1190 |
| 3 | Find | Raise privileges and reach the data stores | T1068, T1530 |
| 4 | Exploit | Copy the data out, then encrypt and demand a ransom | T1567, T1486 |

## OS3: The attacker plants malicious code through the build pipeline or a poisoned open-source model, which reaches customers

| # | Phase | Attacker action | ATT&CK |
|---|---|---|---|
| 1 | Know | Study the public dependencies and the models the company reuses | T1593 |
| 2 | Get in | Publish a poisoned package or model that the build pulls in | T1195.001, T1195.002 |
| 3 | Find | Run inside the build pipeline | T1059 |
| 4 | Exploit | Ship the altered release or model to customers | T1195.002, T1565 |

## OS4: A departing employee copies models and code to a personal account

| # | Phase | Attacker action | ATT&CK |
|---|---|---|---|
| 1 | Get in | Use their own legitimate access | T1078 |
| 2 | Find | Pull the repositories and the model storage | T1213.003, T1530 |
| 3 | Exploit | Upload them to a personal cloud storage | T1567.002 |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | CEO (acting security lead) |
| 1.0 | | Approved by management | |
