# Incident procedure

1. **Report.** Anyone reports through a single channel (a security mailbox or a dedicated chat). Rule: report first, never investigate alone.
2. **Qualify.** Is it really an incident? Note the time, the source and the first facts.
3. **Severity.**

   | Level | Meaning |
   |---|---|
   | Critical | Data leaked, a production service down, or an attacker active |
   | High | An account or server compromised but contained |
   | Medium | An attempt or suspicious activity, with no impact confirmed |
   | Low | An event to log |

4. **Contain.** Revoke the access, isolate the machine, rotate the secrets. Keep the evidence before wiping anything (logs, timestamps).
5. **Eradicate and recover.** Fix the cause, restore, check, then return to normal.
6. **Communicate.** Inform management at High and above. If personal data is involved, assess the GDPR notification (72 hours). Inform clients if their data or service is affected.
7. **Close.** Write a short report: timeline, cause, actions, owner and date. Log it in the incident register and update the procedure if a step was missing.
