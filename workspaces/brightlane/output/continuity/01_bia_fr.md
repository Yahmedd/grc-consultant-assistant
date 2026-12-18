# Analyse d'impact sur l'activité (BIA)

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| BCM-01 | 0.1 | Projet | 2027-01-15 | Dirigeant (sécurité par intérim) | Direction | Interne | ISO 22301 8.2.2, ISO 27001 A.5.30 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Chaque activité, le temps d'arrêt qu'elle supporte (DMIA), l'objectif de reprise (RTO, toujours sous la DMIA) et la perte de données acceptée (PDMA). Les impacts sont notés de 1 (mineur) à 4 (grave). Les chiffres provisoires sont à confirmer avec chaque responsable d'activité.

| Niveau | ID | Activité | DMIA | RTO | PDMA | Financier | Clients | Juridique | Image | Dépend de | Confirmé |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T2 | SVC | Service client (application et API) | 8 h | 4 h | 1 h | 4 | 4 | 2 | 4 | AS-01, AS-03, AS-06, AS-07 | provisoire |
| T2 | SUP | Support client | 24 h | 12 h | 24 h | 2 | 3 | 1 | 3 | AS-04, AS-05, AS-07 | provisoire |
| T3 | MOD | Entraînement et mise en production des modèles | 3 jours | 36 h | 24 h | 2 | 2 | 1 | 1 | AS-03, AS-06, AS-07 | provisoire |
| T4 | BIL | Facturation | 5 jours | 60 h | 24 h | 3 | 1 | 2 | 1 | AS-01, AS-04 | provisoire |
| T4 | DEV | Développement produit | 5 jours | 60 h | 4 h | 2 | 1 | 1 | 1 | AS-03, AS-05, AS-07 | provisoire |
| T4 | HR | Paie et RH | 5 jours | 60 h | 24 h | 1 | 1 | 2 | 1 | AS-02, AS-07 | provisoire |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Dirigeant (sécurité par intérim) |
| 1.0 | | Approuvé par la direction | |
