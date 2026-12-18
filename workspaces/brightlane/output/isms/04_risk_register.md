# Risk register and treatment plan

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| ISMS-04 | 0.1 | Draft | 2027-01-15 | CEO (acting security lead) | Management | Internal | ISO 27001 6.1.2, 6.1.3, 8.2, 8.3 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

Vulnerability scan of 2026-12-18: 2 flaw(s) that attackers use now were found on the client's own hosts, so the likelihood of R08 is raised by two levels. See output/scan_*.md.

10 risks for this profile. 6 stay high or critical after current controls.

| ID | Threat | Asset | Before | After | Treatment | Action | Owner |
|---|---|---|---|---|---|---|---|
| R01 | Ransomware stops the core services | AS-03 Hosting: Google Cloud (Belgium region) | 12 Critical | 8 High | Reduce | A.8.7 Protection against malware; A.5.30 IT ready to keep the business running after a disruption | CEO (acting security lead) |
| R02 | Phishing leads to a stolen staff account | AS-04 Email and collaboration tools; AS-07 Staff and their know-how | 9 High | 6 Medium | Reduce | A.6.3 Security awareness and training for staff; A.5.17 Protecting login secrets (passwords, keys, tokens) | CEO (acting security lead) |
| R04 | Personal data of clients or staff exposed | AS-01 Customer data; AS-02 Staff and HR data | 8 High | 8 High | Reduce | A.5.34 Protecting personal data and privacy (GDPR); A.8.11 Hiding or anonymising sensitive data (masking); A.5.12 Sorting data by sensitivity level | CEO (acting security lead) |
| R05 | Cloud setting error makes data public | AS-03 Hosting: Google Cloud (Belgium region) | 12 Critical | 12 Critical | Reduce | A.5.23 Security of cloud services used by the company; A.8.9 Secure, documented system configurations; A.8.32 Controlling changes to systems | CEO (acting security lead) |
| R07 | Staff keep more access than they need | AS-03 Hosting: Google Cloud (Belgium region); AS-04 Email and collaboration tools | 8 High | 8 High | Reduce | A.5.15 Rules for who can access what, based on need; A.5.18 Granting, reviewing and removing access rights; A.8.2 Limiting and controlling admin rights | CEO (acting security lead) |
| R08 | A known flaw is exploited before it is patched | AS-03 Hosting: Google Cloud (Belgium region); AS-05 Laptops and phones | 16 Critical | 16 Critical | Reduce | Fix the exploited flaws found by the scan (output/scan_*.md); A.8.8 Finding and fixing technical vulnerabilities (patching); A.8.19 Controlling software installed on production systems | CEO (acting security lead) |
| R09 | Service down for hours with no working restore | AS-03 Hosting: Google Cloud (Belgium region) | 8 High | 4 Medium | Reduce | A.8.14 Redundant systems to avoid a single point of failure; A.5.29 Keeping security in place during a crisis or outage | CEO (acting security lead) |
| R10 | A legal notification deadline is missed | AS-01 Customer data; AS-02 Staff and HR data | 8 High | 8 High | Reduce | A.5.24 Getting ready to handle security incidents (plan, roles); A.5.26 Responding to security incidents; A.5.31 Knowing the laws, regulations and contract terms that apply | CEO (acting security lead) |
| R11 | Confidential data pasted into AI tools | AS-06 AI tools in use | 6 Medium | 6 Medium | Reduce | A.5.10 Rules on how staff may use company data and equipment; A.5.12 Sorting data by sensitivity level; A.6.3 Security awareness and training for staff | CEO (acting security lead) |
| R13 | A laptop is lost or stolen | AS-05 Laptops and phones | 4 Medium | 4 Medium | Reduce | A.8.1 Securing laptops, phones and other user devices; A.7.9 Security of devices used outside the office; A.8.24 Using encryption and managing keys | CEO (acting security lead) |

The draft Statement of Applicability from the gap analysis lists every Annex A control; this register shows why each one matters here.

## Assets
From workspaces/<client>/assets.csv. Criticality 1 to 3 for confidentiality, integrity, availability; the highest one raises the impact of the linked risks.

| ID | Asset | Type | Owner | C | I | A |
|---|---|---|---|---|---|---|
| AS-01 | Customer data | Information | CEO (acting security lead) | 3 | 3 | 2 |
| AS-02 | Staff and HR data | Information | CEO (acting security lead) | 3 | 2 | 1 |
| AS-03 | Hosting: Google Cloud (Belgium region) | System | CEO (acting security lead) | 3 | 3 | 3 |
| AS-04 | Email and collaboration tools | System | CEO (acting security lead) | 2 | 2 | 2 |
| AS-05 | Laptops and phones | Device | CEO (acting security lead) | 2 | 1 | 1 |
| AS-06 | AI tools in use | System | CEO (acting security lead) | 2 | 2 | 1 |
| AS-07 | Staff and their know-how | People | CEO (acting security lead) | 2 | 1 | 2 |

## Approval of the treatment plan
Management approves the plan and the resources it needs. Without this signature the register is a draft.

| Name | Role | Date | Signature |
|---|---|---|---|
|  | CEO / management |  |  |
|  | CEO (acting security lead) |  |  |

## Acceptance of residual risks
Each residual risk is accepted by its owner. High or critical residual risks are accepted by management only, in writing.

| ID | Residual level | Who must accept | Name | Date | Signature |
|---|---|---|---|---|---|
| R01 | High | Management |  |  |  |
| R02 | Medium | CEO (acting security lead) |  |  |  |
| R04 | High | Management |  |  |  |
| R05 | Critical | Management |  |  |  |
| R07 | High | Management |  |  |  |
| R08 | Critical | Management |  |  |  |
| R09 | Medium | CEO (acting security lead) |  |  |  |
| R10 | High | Management |  |  |  |
| R11 | Medium | CEO (acting security lead) |  |  |  |
| R13 | Medium | CEO (acting security lead) |  |  |  |

## Versions
| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | CEO (acting security lead) |
| 1.0 |  | Approved by management |  |
