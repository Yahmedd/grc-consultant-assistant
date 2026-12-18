# Registre des dérogations

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| ISMS-10 | 0.1 | Projet | 2027-01-15 | Responsable sécurité | Direction | Interne | ISO 27001 6.1.3, A.5.1 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Quand une règle ne peut pas encore être respectée, on ne le cache pas : on l'écrit ici avec la raison, une mesure compensatoire, qui l'a approuvée et sa date de fin. Une dérogation expirée est renouvelée par la direction ou close.

| ID | Mesure | Règle non respectée | Pourquoi | Mesure compensatoire | Responsable | Approuvé par | Approuvé le | Fin le | État |
|---|---|---|---|---|---|---|---|---|---|
| EX-01 | A.8.5 | MFA on every admin account | Legacy settlement console cannot do MFA until the 2027 upgrade | Access only from the admin VPN, IP allow-list, monthly log review | CTO | CEO | 2026-07-01 | 2027-03-31 | Active |
| EX-02 | A.5.22 | Yearly security review of key suppliers | Sendora has not sent its 2026 SOC 2 report yet | Questionnaire answered, contract clause asks for the report | Security Officer | CEO | 2026-06-15 | 2026-12-31 | Expirée |
| EX-03 | A.8.8 | Critical patches within 14 days | Card terminal firmware patched by the vendor only | Terminals on a separate network segment, vendor patch log | IT Lead | CEO | 2026-09-01 | 2027-08-31 | Active |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
