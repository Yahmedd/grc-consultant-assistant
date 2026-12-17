# Tabletop exercise

## Example scenario (made up): a cloud API key leaked in a public Git repository

| Inject | What happens | Questions for the team |
|---|---|---|
| 1 | A developer receives an automatic alert from the Git platform: a secret was detected in a public repository | Who do you tell? What do you do in the first 15 minutes? |
| 2 | The cloud bill shows unusual compute usage since last night | How do you contain it? Who can revoke the key? Where are the logs? |
| 3 | The key also had read access to a storage bucket with client files | Is it a data breach? Who decides on notification? What do you tell the client? |
| 4 | Two days later, a journalist or a client asks questions | Who speaks, and what do you say? |

## What makes a good exercise

- 60 to 90 minutes, all roles present (management, CTO, developers).
- One facilitator who does not give the answers, and one person taking notes.
- A realistic scenario, close to the company's real risks, not shown to the team in advance.
- Injects that force decisions, not just technical answers.

## The debrief

- What worked.
- Where people hesitated: who to call, missing access, a missing procedure.
- 3 to 5 actions, each with an owner and a date.
- Update the incident procedure afterwards.
- A short written report kept as ISO 27001 evidence.
