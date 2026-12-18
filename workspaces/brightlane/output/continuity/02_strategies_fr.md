# Stratégies de continuité

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| BCM-02 | 0.1 | Projet | 2027-01-15 | Dirigeant (sécurité par intérim) | Direction | Interne | ISO 22301 8.3 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

La façon de reprendre dépend du temps d'arrêt que chaque activité supporte. Reprendre vite coûte plus cher : on le réserve aux activités qui en ont besoin.

| Niveau | Arrêt supportable | Activités | Stratégie |
|---|---|---|---|
| T2 | ≤ 24 h | Service client (application et API), Support client | Secours tiède : environnement reconstruit à partir du code et de sauvegardes récentes en moins d'une journée, restauration testée chaque trimestre |
| T3 | ≤ 72 h | Entraînement et mise en production des modèles | Restauration des sauvegardes dans un nouvel environnement, testée une fois par an |
| T4 | > 72 h | Facturation, Développement produit, Paie et RH | Mode dégradé manuel, restauration quand c'est possible |

## Écarts à combler

| Élément | Écart |
|---|---|
| SVC | Chiffres provisoires : à confirmer avec le responsable de l'activité en atelier BIA |
| SUP | Chiffres provisoires : à confirmer avec le responsable de l'activité en atelier BIA |
| MOD | Chiffres provisoires : à confirmer avec le responsable de l'activité en atelier BIA |
| BIL | Chiffres provisoires : à confirmer avec le responsable de l'activité en atelier BIA |
| DEV | Chiffres provisoires : à confirmer avec le responsable de l'activité en atelier BIA |
| HR | Chiffres provisoires : à confirmer avec le responsable de l'activité en atelier BIA |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Dirigeant (sécurité par intérim) |
| 1.0 | | Approuvé par la direction | |
