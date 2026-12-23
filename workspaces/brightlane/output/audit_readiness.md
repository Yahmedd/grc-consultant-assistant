# Certification audit readiness: Brightlane AI

_ISO 27001 · planned audit date 2027-09-01 · self-check, not the certification body's checklist_

**Stage 1** reads the documents. **Stage 2** checks that the ISMS really runs. A blocker is what an auditor would likely raise as a major nonconformity; a watch point, as a minor one or an observation.

- Stage 1 (documents): **Not yet**: 9/14 checks pass, 4 blocker(s), 1 watch point(s)
- Stage 2 (in operation): **Not yet**: 2/10 checks pass, 5 blocker(s), 3 watch point(s)

## Stage 1: documents

| | Clause | Check | What to do |
|---|---|---|---|
| ⛔ | 4.3 | ISMS scope | Approve it and record the approval (ISMS-01) in isms_records.csv |
| ✅ | 4.1, 4.2 | Context and interested parties |  |
| ⛔ | 5.2 | Information security policy | Approve it and record the approval (POL-01) in isms_records.csv |
| ✅ | 6.1.2 | Risk assessment method (ISMS method or EBIOS RM) |  |
| ⛔ | 6.1.3, 8.2, 8.3 | Risk assessment and treatment plan (EBIOS RM) | Have management approve the EBIOS RM treatment and residual risks (EBIOS-05), or the ISMS risk register (ISMS-04), and record it in isms_records.csv |
| ⛔ | 6.1.3 d | Statement of Applicability | Justify why these controls do not apply: A.8.30 |
| ✅ | 6.2 | Security objectives |  |
| ✅ | 7.5 | Document register and version control |  |
| ✅ | A.5.24-A.5.26 | Incident procedure |  |
| ✅ | A.5.15-A.5.18 | Access control policy |  |
| ✅ | A.5.19-A.5.22 | Supplier security policy |  |
| ✅ | A.5.9 | Asset inventory |  |
| ✅ | A.5.29, A.5.30 | Continuity plan and IT recovery plan |  |
| ⚠️ | 7.5 | No blanks left in the documents (7 found) | Fill the [TO COMPLETE] markers with the client's facts |

## Stage 2: the ISMS in operation

| | Clause | Check | What to do |
|---|---|---|---|
| ⛔ | 9, 10 | ISMS running for 3 months or more (0 so far) | Start running the ISMS now; plan the audit at least 3 months after the policy and scope are approved |
| ⛔ | 9.2 | Internal audit done in the last 12 months | Run the full internal audit from the audit programme (07) and record it |
| ⛔ | 9.3 | Management review held after the internal audit | Hold the management review (08) with the internal audit results and record it |
| ⚠️ | 7.2, 7.3 | Awareness training delivered and recorded | Deliver the training in the plan (06) and keep the attendance list |
| ⚠️ | A.5.30 | Continuity exercise held in the last 12 months | Run the tabletop exercise (BCM-06) and record it (type exercise) |
| ⛔ | 8.1, 6.1.3 | No applicable requirement left not started (50 left) | Start these, or justify them in the SoA: 4.4, 6.1.1, 6.1.2, 6.1.3, 6.2, 6.3, 7.1, 7.3 |
| ✅ | 9.1 | Proof less than 12 months old (0 expired by the audit date) |  |
| ✅ | 6.1.3 | No expired exception |  |
| ⚠️ | 10.2 | No urgent (P1) ISO 27001 action past its due date (26) | Close them or record why they moved: 4.1, 4.2, 4.3, 4.4, 5.1, 5.2, 5.3, 6.1.1 |
| ⛔ | A.8.8 | No exploited flaw left open on the client's systems | Fix and rescan: GitLab account takeover via password reset; Linux kernel Dirty COW privilege escalation |

Record approvals, the internal audit, the management review and training in `isms_records.csv` (type, date, reference, by, notes).
