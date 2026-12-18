# Analyse d'impact sur l'activité (BIA)

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| BCM-01 | 0.1 | Projet | 2027-01-15 | Responsable sécurité | Direction | Interne | ISO 22301 8.2.2, ISO 27001 A.5.30 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Chaque activité, le temps d'arrêt qu'elle supporte (DMIA), l'objectif de reprise (RTO, toujours sous la DMIA) et la perte de données acceptée (PDMA). Les impacts sont notés de 1 (mineur) à 4 (grave). Les chiffres provisoires sont à confirmer avec chaque responsable d'activité.

| Niveau | ID | Activité | DMIA | RTO | PDMA | Financier | Clients | Juridique | Image | Dépend de | Confirmé |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | PAY | Traitement des paiements | 4 h | 2 h | 15 min | 4 | 4 | 4 | 4 | AS-01, AS-03, AS-04, AS-05, AS-12, AS-09 | oui |
| T1 | FRD | Surveillance de la fraude | 4 h | 2 h | 1 h | 3 | 3 | 4 | 3 | AS-01, AS-04, AS-05, AS-08 | oui |
| T2 | SET | Règlement et rapprochement | 24 h | 12 h | 1 h | 4 | 3 | 4 | 2 | AS-01, AS-04, AS-05 | oui |
| T2 | SUP | Support client | 24 h | 12 h | 24 h | 2 | 3 | 1 | 3 | AS-06, AS-07, AS-12, AS-11 | oui |
| T3 | REG | Déclarations réglementaires | 3 jours | 36 h | 24 h | 1 | 1 | 4 | 2 | AS-01, AS-06, AS-12 | oui |
| T3 | KYC | Entrée en relation (KYC) | 3 jours | 36 h | 24 h | 2 | 2 | 3 | 1 | AS-01, AS-04, AS-05 | provisoire |
| T4 | HR | Paie et RH | 5 jours | 60 h | 24 h | 1 | 1 | 2 | 1 | AS-02, AS-12, AS-10 | provisoire |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
