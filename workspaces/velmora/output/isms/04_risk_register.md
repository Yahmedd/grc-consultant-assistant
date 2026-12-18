# Risk register and treatment plan

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| ISMS-04 | 0.1 | Draft | 2027-01-15 | Security Officer | Management | Internal | ISO 27001 6.1.2, 6.1.3, 8.2, 8.3 |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

Vulnerability scan of 2026-12-18: 5 flaw(s) that attackers use now were found on the client's own hosts, so the likelihood of R08 is raised by two levels and R01 (ransomware) by one. See output/scan_*.md.

15 risks for this profile. 4 stay high or critical after current controls.

| ID | Threat | Asset | Before | After | Treatment | Action | Owner |
|---|---|---|---|---|---|---|---|
| R01 | Ransomware stops the core services | AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud | 16 Critical | 12 Critical | Reduce | Apply the fixes listed in the threat watch; A.5.30 IT ready to keep the business running after a disruption | Security Officer |
| R02 | Phishing leads to a stolen staff account | AS-06 Email and collaboration tools; AS-12 Staff and their know-how | 9 High | 6 Medium | Reduce | A.6.3 Security awareness and training for staff; A.5.17 Protecting login secrets (passwords, keys, tokens) | Security Officer |
| R03 | Card data stolen from payment systems | AS-03 Card data | 8 High | 4 Medium | Reduce | A.8.12 Preventing data leaks | Security Officer |
| R04 | Personal data of clients or staff exposed | AS-01 Customer data; AS-02 Staff and HR data | 8 High | 4 Medium | Reduce | A.8.11 Hiding or anonymising sensitive data (masking) | Security Officer |
| R05-1 | Cloud setting error makes data public | AS-04 Hosting: AWS (Paris region) | 12 Critical | 8 High | Reduce | A.5.23 Security of cloud services used by the company | Security Officer |
| R05-2 | Cloud setting error makes data public | AS-05 Hosting: OVHcloud | 12 Critical | 8 High | Reduce | A.5.23 Security of cloud services used by the company | Security Officer |
| R06-1 | A key supplier fails or is breached | AS-09 Nimbus Hosting | 6 Medium | 3 Low | Accept | Controls in place, keep monitoring | Security Officer |
| R06-2 | A key supplier fails or is breached | AS-10 Clarivo HR | 6 Medium | 3 Low | Accept | Controls in place, keep monitoring | Security Officer |
| R06-3 | A key supplier fails or is breached | AS-11 Sendora | 6 Medium | 3 Low | Accept | Controls in place, keep monitoring | Security Officer |
| R07 | Staff keep more access than they need | AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud; AS-06 Email and collaboration tools | 8 High | 4 Medium | Accept | Controls in place, keep monitoring | Security Officer |
| R08 | A known flaw is exploited before it is patched | AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud; AS-07 Laptops and phones | 16 Critical | 8 High | Reduce | Fix the exploited flaws found by the scan (output/scan_*.md) | Security Officer |
| R09 | Service down for hours with no working restore | AS-04 Hosting: AWS (Paris region); AS-05 Hosting: OVHcloud | 8 High | 4 Medium | Reduce | A.8.14 Redundant systems to avoid a single point of failure | Security Officer |
| R10 | A legal notification deadline is missed | AS-01 Customer data; AS-02 Staff and HR data | 8 High | 4 Medium | Accept | Controls in place, keep monitoring | Security Officer |
| R11 | Confidential data pasted into AI tools | AS-08 AI tools in use | 6 Medium | 4 Medium | Reduce | A.6.3 Security awareness and training for staff | Security Officer |
| R13 | A laptop is lost or stolen | AS-07 Laptops and phones | 4 Medium | 2 Low | Accept | A.7.9 Security of devices used outside the office | Security Officer |

The draft Statement of Applicability from the gap analysis lists every Annex A control; this register shows why each one matters here.

## Assets
From workspaces/<client>/assets.csv. Criticality 1 to 3 for confidentiality, integrity, availability; the highest one raises the impact of the linked risks.

| ID | Asset | Type | Owner | C | I | A |
|---|---|---|---|---|---|---|
| AS-01 | Customer data | Information | Security Officer | 3 | 3 | 2 |
| AS-02 | Staff and HR data | Information | Security Officer | 3 | 2 | 1 |
| AS-03 | Card data | Information | Security Officer | 3 | 3 | 2 |
| AS-04 | Hosting: AWS (Paris region) | System | Security Officer | 3 | 3 | 3 |
| AS-05 | Hosting: OVHcloud | System | Security Officer | 3 | 3 | 3 |
| AS-06 | Email and collaboration tools | System | Security Officer | 2 | 2 | 2 |
| AS-07 | Laptops and phones | Device | Security Officer | 2 | 1 | 1 |
| AS-08 | AI tools in use | System | Security Officer | 2 | 2 | 1 |
| AS-09 | Nimbus Hosting | Supplier | Security Officer | 2 | 2 | 2 |
| AS-10 | Clarivo HR | Supplier | Security Officer | 2 | 2 | 2 |
| AS-11 | Sendora | Supplier | Security Officer | 2 | 2 | 2 |
| AS-12 | Staff and their know-how | People | Security Officer | 2 | 1 | 2 |

## Approval of the treatment plan
Management approves the plan and the resources it needs. Without this signature the register is a draft.

| Name | Role | Date | Signature |
|---|---|---|---|
|  | CEO / management |  |  |
|  | Security Officer |  |  |

## Acceptance of residual risks
Each residual risk is accepted by its owner. High or critical residual risks are accepted by management only, in writing.

| ID | Residual level | Who must accept | Name | Date | Signature |
|---|---|---|---|---|---|
| R01 | Critical | Management |  |  |  |
| R02 | Medium | Security Officer |  |  |  |
| R03 | Medium | Security Officer |  |  |  |
| R04 | Medium | Security Officer |  |  |  |
| R05-1 | High | Management |  |  |  |
| R05-2 | High | Management |  |  |  |
| R06-1 | Low | Security Officer |  |  |  |
| R06-2 | Low | Security Officer |  |  |  |
| R06-3 | Low | Security Officer |  |  |  |
| R07 | Medium | Security Officer |  |  |  |
| R08 | High | Management |  |  |  |
| R09 | Medium | Security Officer |  |  |  |
| R10 | Medium | Security Officer |  |  |  |
| R11 | Medium | Security Officer |  |  |  |
| R13 | Low | Security Officer |  |  |  |

## Versions
| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | Security Officer |
| 1.0 |  | Approved by management |  |
