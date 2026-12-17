# Choosing a password manager and secrets model

## Criteria

- **Security:** end-to-end encryption, MFA, independent audits, open source.
- **Sovereignty:** where the data is hosted (EU or not), US CLOUD Act exposure, self-hosting possible.
- **Cost** at the team's size, now and as it grows.
- **Usability:** browser extensions, mobile, sharing between people. If it is painful, people go back to notes.
- **Recovery and backup:** what happens if the admin is unavailable or the server dies.
- **Operations:** who maintains it and how much work it takes.

## Public products to compare

| Product | Model |
|---|---|
| Bitwarden | SaaS |
| Vaultwarden | Self-hosted, Bitwarden-compatible |
| KeePassXC | Local file, no server |
| 1Password | SaaS, non-EU |
| Cloud secret managers (HashiCorp Vault, AWS, Azure, Google, EU cloud providers) | For application secrets |

## The model I recommend: separate people from applications

Defence in depth: if one side is compromised, the other is not.

- **People's passwords** go in a team password manager. Choose SaaS or self-hosted with the criteria above. If self-hosted: not reachable from the internet, sign-ups closed, MFA mandatory, encrypted daily backups, and a sealed recovery envelope held by management.
- **Application secrets** (API keys, database passwords) go in a secret manager with versioning and access control, never in `.env` files or in the code.
