# Brightlane AI (fictional): AI agent register and risk checks

Report date: 2027-01-15. Based on what the client declared and exported; an agent nobody declared and that left no file here is not in this report.

**8 agents, 17 findings** (9 high, 8 medium, 0 low). 1 agent(s) without any finding or missing answer.

## Findings

| Severity | Agent | Finding | What to do | OWASP | ISO 42001 | ISO 27001 |
|---|---|---|---|---|---|---|
| **high** | AG-1 Support reply agent | Reads outside content, sees private data and can send it out: hidden instructions in a document or email could leak data | Remove one of the three (outside content, private data, sending), or have a person check before anything leaves | ASI01 | A.9.4 | A.8.12 |
| **high** | AG-3 CRM clean-up | Can delete with no written reason | Reduce to read-only, or have the owner write why it is needed | ASI02 | A.9.4 | A.8.2 |
| **high** | AG-3 CRM clean-up | Its creator has left the company | Check whose account it runs under and move it to an active owner | ASI03 | A.3.2 | A.5.16 |
| **high** | AG-4 Invoice helper | Possible secret written in invoice_helper.md, line 2 | Revoke the secret, create a new one and keep it in a vault | ASI03 | A.6.2.3 | A.5.17 |
| **high** | AG-5 Coding agent | Possible secret written in coding_agent_mcp.json, field 'internal-docs.headers.Authorization' | Revoke the secret, create a new one and keep it in a vault | ASI03 | A.6.2.3 | A.5.17 |
| **high** | AG-5 Coding agent | Connection 'internal-docs' is not encrypted (http) | Use HTTPS or stop the connection | ASI07 | A.10.3 | A.8.24 |
| **high** | AG-7 Browser assistant | Reads outside content, sees private data and can send it out: hidden instructions in a document or email could leak data | Remove one of the three (outside content, private data, sending), or have a person check before anything leaves | ASI01 | A.9.4 | A.8.12 |
| **high** | AG-7 Browser assistant | Can execute with no written reason | Reduce to read-only, or have the owner write why it is needed | ASI02 | A.9.4 | A.8.2 |
| **high** | AG-7 Browser assistant | Not permitted, but used 4 days ago | Stop it and remove its access | ASI10 | A.9.2 | A.5.10 |
| **medium** | AG-3 CRM clean-up | Used without a decision (in review) | Decide: approve, allow or refuse | ASI10 | A.9.2 | A.5.10 |
| **medium** | AG-4 Invoice helper | Bank account number in invoice_helper.md, line 3 | Confirm whether it is personal data and remove it from the file | LLM02 | A.4.3 | A.5.34 |
| **medium** | AG-5 Coding agent | Connection 'database' installs '@fictional/database-mcp' without a fixed version | Fix the exact version after checking the publisher | ASI04 | A.10.3 | A.5.21 |
| **medium** | AG-5 Coding agent | Connection 'database' is in coding_agent_mcp.json but not in the register | Find who uses it and add it to the register | ASI10 | A.4.4 | A.5.9 |
| **medium** | AG-6 Meeting summariser | The whole company can use it and it can change or send data | Limit access to the people who need it | ASI03 | A.9.2 | A.5.15 |
| **medium** | AG-6 Meeting summariser | Not used for 148 days but keeps its access | Remove its access, or have the owner confirm it is still needed | ASI03 | A.6.2.6 | A.5.18 |
| **medium** | - (not in the register) | marketing_mcp.json belongs to no agent in the register | Find who uses it and add it to the register | ASI10 | A.4.4 | A.5.9 |
| **medium** | - (not in the register) | Connection 'newsletter': no authentication visible in the configuration | Confirm how the server authenticates; require it if it does not | ASI07 | A.10.3 | A.8.5 |

## Register

| ID | Agent | Owner | Who can use it | Access | Status | Findings | Missing answers |
|---|---|---|---|---|---|---|---|
| AG-1 | Support reply agent | Head of support | team | tickets: read, crm: read, mail: send | approved | 1 | - |
| AG-2 | Release notes writer | CTO | team | code: read | approved | 0 | - |
| AG-3 | CRM clean-up | - | private | crm: read, crm: delete | in review | 3 | 1 |
| AG-4 | Invoice helper | Finance officer | org | invoices: read | allowed | 2 | - |
| AG-5 | Coding agent | CTO | team | code: read, code: write, terminal: execute | approved | 4 | - |
| AG-6 | Meeting summariser | Office manager | org | calendar: read, notes: send | allowed | 2 | - |
| AG-7 | Browser assistant | Sales manager | private | browser: execute | not permitted | 3 | - |
| AG-8 | Candidate mailer | HR lead | ? | ? | in review | 0 | 4 |

OWASP references: Top 10 for Agentic Applications 2026 (ASI) and Top 10 for LLM Applications 2025 (LLM). The mapping to ISO controls is my own reading.
