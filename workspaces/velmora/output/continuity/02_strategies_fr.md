# Stratégies de continuité

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| BCM-02 | 0.1 | Projet | 2027-01-15 | Responsable sécurité | Direction | Interne | ISO 22301 8.3, DORA Art. 11 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

La façon de reprendre dépend du temps d'arrêt que chaque activité supporte. Reprendre vite coûte plus cher : on le réserve aux activités qui en ont besoin.

| Niveau | Arrêt supportable | Activités | Stratégie |
|---|---|---|---|
| T1 | ≤ 4 h | Traitement des paiements, Surveillance de la fraude | Secours qui reprend en quelques heures : second site ou région synchronisé, bascule testée deux fois par an, plus le mode dégradé manuel |
| T2 | ≤ 24 h | Règlement et rapprochement, Support client | Secours tiède : environnement reconstruit à partir du code et de sauvegardes récentes en moins d'une journée, restauration testée chaque trimestre |
| T3 | ≤ 72 h | Déclarations réglementaires, Entrée en relation (KYC) | Restauration des sauvegardes dans un nouvel environnement, testée une fois par an |
| T4 | > 72 h | Paie et RH | Mode dégradé manuel, restauration quand c'est possible |

## Écarts à combler

| Élément | Écart |
|---|---|
| KYC | Chiffres provisoires : à confirmer avec le responsable de l'activité en atelier BIA |
| HR | Chiffres provisoires : à confirmer avec le responsable de l'activité en atelier BIA |
| AS-01 | Customer data : une perte limitée à 15 min exige une réplication continue, pas seulement des sauvegardes nocturnes |
| AS-03 | Card data : une perte limitée à 15 min exige une réplication continue, pas seulement des sauvegardes nocturnes |
| AS-04 | Hosting: AWS (Paris region) : une perte limitée à 15 min exige une réplication continue, pas seulement des sauvegardes nocturnes |
| AS-05 | Hosting: OVHcloud : une perte limitée à 15 min exige une réplication continue, pas seulement des sauvegardes nocturnes |
| AS-09 | Nimbus Hosting doit être rétabli sous 2 h : inscrire ce délai et un plan de sortie testé dans le contrat |
| AS-11 | Sendora doit être rétabli sous 12 h : inscrire ce délai et un plan de sortie testé dans le contrat |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
