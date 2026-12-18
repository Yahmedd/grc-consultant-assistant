# Contrôle e-mail et domaine : example.com

_Velmora Payments · 2026-12-18 · lecture seule des enregistrements publics · autorisation : Demo only: example.com is reserved for documentation (RFC 2606); a real client signs a written authorisation_

| Contrôle | Résultat | Constaté | Que faire | ISO 27001 |
|---|---|---|---|---|
| SPF | OK | `v=spf1 -all` | Correct. | A.5.14, A.8.20 |
| DMARC | OK | `v=DMARC1;p=reject;sp=reject;adkim=s;aspf=s` | Correct. | A.5.14, A.8.20 |
| DKIM | Info | `-` | Pas de clé DKIM sur les noms courants : demander le sélecteur au fournisseur de messagerie, puis vérifier. | A.5.14, A.8.24 |
| MTA-STS | Info | `-` | Facultatif : MTA-STS impose le chiffrement des e-mails reçus. | A.5.14, A.8.24 |
| TLS | OK | `TLSv1.3` | Correct. | A.8.24, A.8.20 |
| Certificat | OK | `SSL Corporation, expires 2027-02-22 (66 d)` | Correct. | A.8.24, A.8.9 |
| security.txt | Info | `-` | Facultatif : publier /.well-known/security.txt pour indiquer où signaler une faille. | A.5.5, A.8.8 |

Preuve datée pour le registre : `checks/domain_example.com_2026-12-18.json`. À refaire tous les 3 mois ou après un changement de messagerie.
