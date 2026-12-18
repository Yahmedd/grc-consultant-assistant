# Plan de reprise informatique (PRA)

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| BCM-04 | 0.1 | Projet | 2027-01-15 | Dirigeant (sécurité par intérim) | Direction | Interne | ISO 27001 A.5.30, A.8.13, A.8.14 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Systèmes et fournisseurs dans l'ordre où ils doivent revenir, fixé par l'activité la plus exigeante qui en dépend.

| # | Système | Reprise sous | Perte acceptée | Nécessaire pour | Dernier test de restauration |
|---|---|---|---|---|---|
| 1 | AS-01 Customer data | 4 h | 1 h | Service client (application et API), Facturation | [À COMPLÉTER] |
| 2 | AS-03 Hosting: Google Cloud (Belgium region) | 4 h | 1 h | Service client (application et API), Entraînement et mise en production des modèles, Développement produit | [À COMPLÉTER] |
| 3 | AS-06 AI tools in use | 4 h | 1 h | Service client (application et API), Entraînement et mise en production des modèles | [À COMPLÉTER] |
| 4 | AS-05 Laptops and phones | 12 h | 4 h | Support client, Développement produit | [À COMPLÉTER] |
| 5 | AS-04 Email and collaboration tools | 12 h | 24 h | Support client, Facturation | [À COMPLÉTER] |
| 6 | AS-02 Staff and HR data | 60 h | 24 h | Paie et RH | [À COMPLÉTER] |

## Sauvegardes

- Trois copies, sur deux supports différents, dont une hors ligne ou immuable pour que le rançongiciel ne puisse pas l'atteindre
- Fréquence des sauvegardes fixée par la perte de données acceptée ci-dessus
- Un test de restauration au moins aussi souvent que le prévoit la stratégie du niveau, avec sa date et sa durée

## Étapes de reprise pour chaque système

1. Vérifier que la cause est maîtrisée (pas de restauration sur un environnement infecté)
2. Reconstruire ou basculer sur l'environnement de secours
3. Restaurer les données depuis la dernière copie saine et les vérifier
4. Tester avec le responsable de l'activité avant d'ouvrir aux utilisateurs
5. Noter les heures dans le journal de décisions : comparer avec l'objectif

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Dirigeant (sécurité par intérim) |
| 1.0 | | Approuvé par la direction | |
