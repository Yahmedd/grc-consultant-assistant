# Email and domain check: example.com

_Velmora Payments · 2026-12-18 · read-only, public records · authorisation: Demo only: example.com is reserved for documentation (RFC 2606); a real client signs a written authorisation_

| Check | Result | Found | What to do | ISO 27001 |
|---|---|---|---|---|
| SPF | OK | `v=spf1 -all` | Good. | A.5.14, A.8.20 |
| DMARC | OK | `v=DMARC1;p=reject;sp=reject;adkim=s;aspf=s` | Good. | A.5.14, A.8.20 |
| DKIM | Info | `-` | No DKIM key on common names: ask the email provider which selector is used, then check it. | A.5.14, A.8.24 |
| MTA-STS | Info | `-` | Optional: MTA-STS forces encrypted delivery of incoming email. | A.5.14, A.8.24 |
| TLS | OK | `TLSv1.3` | Good. | A.8.24, A.8.20 |
| Certificate / Certificat | OK | `SSL Corporation, expires 2027-02-22 (66 d)` | Good. | A.8.24, A.8.9 |
| security.txt | Info | `-` | Optional: publish /.well-known/security.txt so researchers know where to report flaws. | A.5.5, A.8.8 |

Dated proof for the register: `checks/domain_example.com_2026-12-18.json`. Repeat every 3 months or after an email change.
