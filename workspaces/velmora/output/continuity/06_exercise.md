# Continuity exercise

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| BCM-06 | 0.1 | Draft | 2027-01-15 | Security Officer | Management | Internal | ISO 22301 8.5, ISO 27001 A.5.30, DORA Art. 11(6) |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

**Scenario: Ransomware through an unpatched flaw (Windows CLFS driver privilege escalation)**

Chosen because the last vulnerability scan found 5 flaw(s) that attackers use now on your systems.

Format: a two-hour tabletop exercise around a table. Nothing is switched off. A facilitator reads each inject; the team says what it does and the plan is checked against it.

No exercise recorded yet: ISO 27001 (A.5.30) and DORA expect the plans to be tested.

## Injects

| Time | What happens | Question to the team | Expected from the plan |
|---|---|---|---|
| T+0 | Payment processing stops. Monitoring alerts, customers start calling. | Who is told first? Who calls the crisis cell? | Crisis cell gathered within 30 min (BCM-05) |
| T+30 min | IT finds encrypted files on servers and a ransom note. | Activate the continuity plan? Isolate what? | Plan activated, decision logged with its time |
| T+1 h | A journalist and a key customer ask what is happening. | What do we say, who says it? | One approved message, sent by the communication lead |
| T+1 h 30 | Is this a reportable incident? Personal data may be involved. | Which authorities, by when? | Clocks started, first notifications drafted (incident mode in the dashboard) |
| T+2 h | The recovery target of Payment processing is reached. | Is the activity back, in normal or degraded mode? Is the restored data clean? | Back within 2 h, or the degraded mode running |

## Evaluation sheet

| Check | Target | Observed | OK |
|---|---|---|---|
| Crisis cell gathered | 30 min |  |  |
| Plan activation decided and logged | 1 h |  |  |
| First message to staff and customers | 1 h |  |  |
| Authority deadlines identified | 2 h |  |  |
| Payment processing back or in degraded mode | 2 h |  |  |
| Fraud monitoring back or in degraded mode | 2 h |  |  |
| Contacts in BCM-05 reachable | 100 % |  |  |

## After the exercise

- Each gap becomes a corrective action (ISMS-09) with an owner and a date
- Record the exercise in isms_records.csv (type exercise): the audit readiness check looks for it

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
