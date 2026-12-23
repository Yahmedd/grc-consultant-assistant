# Questions for agent owners (drafts, nothing has been sent)

## CTO

Hello, we are listing the AI agents used in the company. Can you answer for the ones below?

### AG-2 Release notes writer

- Access: code: read
- Is it still needed, and for what?
- Is every access listed here necessary? If yes, why?

### AG-5 Coding agent

- Access: code: read, code: write, terminal: execute
- Is it still needed, and for what?
- Is every access listed here necessary? If yes, why?
- To fix: Possible secret written in coding_agent_mcp.json, field 'internal-docs.headers.Authorization'. Revoke the secret, create a new one and keep it in a vault.
- To fix: Connection 'internal-docs' is not encrypted (http). Use HTTPS or stop the connection.
- To fix: Connection 'database' installs '@fictional/database-mcp' without a fixed version. Fix the exact version after checking the publisher.
- To fix: Connection 'database' is in coding_agent_mcp.json but not in the register. Find who uses it and add it to the register.

## Finance officer

Hello, we are listing the AI agents used in the company. Can you answer for the ones below?

### AG-4 Invoice helper

- Access: invoices: read
- Is it still needed, and for what?
- Is every access listed here necessary? If yes, why?
- To fix: Possible secret written in invoice_helper.md, line 2. Revoke the secret, create a new one and keep it in a vault.
- To fix: Bank account number in invoice_helper.md, line 3. Confirm whether it is personal data and remove it from the file.

## HR lead

Hello, we are listing the AI agents used in the company. Can you answer for the ones below?

### AG-8 Candidate mailer

- Access: ?
- Is it still needed, and for what?
- Is every access listed here necessary? If yes, why?
- Please also tell us: who can use it; what it can access; does it read content from outside (emails, web, client files); when it was last used.

## Head of support

Hello, we are listing the AI agents used in the company. Can you answer for the ones below?

### AG-1 Support reply agent

- Access: tickets: read, crm: read, mail: send
- Is it still needed, and for what?
- Is every access listed here necessary? If yes, why?
- To fix: Reads outside content, sees private data and can send it out: hidden instructions in a document or email could leak data. Remove one of the three (outside content, private data, sending), or have a person check before anything leaves.

## Office manager

Hello, we are listing the AI agents used in the company. Can you answer for the ones below?

### AG-6 Meeting summariser

- Access: calendar: read, notes: send
- Is it still needed, and for what?
- Is every access listed here necessary? If yes, why?
- To fix: The whole company can use it and it can change or send data. Limit access to the people who need it.
- To fix: Not used for 148 days but keeps its access. Remove its access, or have the owner confirm it is still needed.

## Sales manager

Hello, we are listing the AI agents used in the company. Can you answer for the ones below?

### AG-7 Browser assistant

- Access: browser: execute
- Is it still needed, and for what?
- Is every access listed here necessary? If yes, why?
- To fix: Reads outside content, sees private data and can send it out: hidden instructions in a document or email could leak data. Remove one of the three (outside content, private data, sending), or have a person check before anything leaves.
- To fix: Can execute with no written reason. Reduce to read-only, or have the owner write why it is needed.
- To fix: Not permitted, but used 4 days ago. Stop it and remove its access.

## No owner yet: to ask management

Hello, we are listing the AI agents used in the company. Can you answer for the ones below?

### AG-3 CRM clean-up

- Access: crm: read, crm: delete
- Is it still needed, and for what?
- Is every access listed here necessary? If yes, why?
- Please also tell us: who is responsible for it.
- To fix: Can delete with no written reason. Reduce to read-only, or have the owner write why it is needed.
- To fix: Its creator has left the company. Check whose account it runs under and move it to an active owner.
- To fix: Used without a decision (in review). Decide: approve, allow or refuse.
