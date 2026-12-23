# Certification audit readiness: Velmora Payments

_ISO 27001 · planned audit date 2027-06-01 · self-check, not the certification body's checklist_

**Stage 1** reads the documents. **Stage 2** checks that the ISMS really runs. A blocker is what an auditor would likely raise as a major nonconformity; a watch point, as a minor one or an observation.

- Stage 1 (documents): **Ready**: 13/14 checks pass, 0 blocker(s), 1 watch point(s)
- Stage 2 (in operation): **Not yet**: 5/10 checks pass, 1 blocker(s), 4 watch point(s)

## Stage 1: documents

| | Clause | Check | What to do |
|---|---|---|---|
| ✅ | 4.3 | ISMS scope |  |
| ✅ | 4.1, 4.2 | Context and interested parties |  |
| ✅ | 5.2 | Information security policy |  |
| ✅ | 6.1.2 | Risk assessment method (ISMS method or EBIOS RM) |  |
| ✅ | 6.1.3, 8.2, 8.3 | Risk register and treatment plan |  |
| ✅ | 6.1.3 d | Statement of Applicability |  |
| ✅ | 6.2 | Security objectives |  |
| ✅ | 7.5 | Document register and version control |  |
| ✅ | A.5.24-A.5.26 | Incident procedure |  |
| ✅ | A.5.15-A.5.18 | Access control policy |  |
| ✅ | A.5.19-A.5.22 | Supplier security policy |  |
| ✅ | A.5.9 | Asset inventory |  |
| ✅ | A.5.29, A.5.30 | Continuity plan and IT recovery plan |  |
| ⚠️ | 7.5 | No blanks left in the documents (6 found) | Fill the [TO COMPLETE] markers with the client's facts |

## Stage 2: the ISMS in operation

| | Clause | Check | What to do |
|---|---|---|---|
| ✅ | 9, 10 | ISMS running for 3 months or more (11 so far) |  |
| ✅ | 9.2 | Internal audit done in the last 12 months |  |
| ✅ | 9.3 | Management review held after the internal audit |  |
| ✅ | 7.2, 7.3 | Awareness training delivered and recorded |  |
| ⚠️ | A.5.30 | Continuity exercise held in the last 12 months | Run the tabletop exercise (BCM-06) and record it (type exercise) |
| ⚠️ | 8.1, 6.1.3 | No applicable requirement left not started (1 left) | Start these, or justify them in the SoA: A.8.28 |
| ⚠️ | 9.1 | Proof less than 12 months old (25 expired by the audit date) | Renew: A.5.2, A.5.6, A.5.12, A.5.14, A.5.15, A.5.19, A.5.24, A.5.25 |
| ⚠️ | 6.1.3 | No expired exception | Renew or close: EX-01, EX-02 |
| ✅ | 10.2 | No urgent (P1) ISO 27001 action past its due date (0) |  |
| ⛔ | A.8.8 | No exploited flaw left open on the client's systems | Fix and rescan: Windows CLFS driver privilege escalation; Atlassian Confluence OGNL injection; Fortinet FortiOS SSL VPN improper authentication; Fortinet FortiOS SSL VPN path traversal |

Record approvals, the internal audit, the management review and training in `isms_records.csv` (type, date, reference, by, notes).
