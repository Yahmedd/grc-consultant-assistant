# Plan de continuité d'activité (PCA)

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| BCM-03 | 0.1 | Projet | 2027-01-15 | Dirigeant (sécurité par intérim) | Direction | Interne | ISO 22301 8.4, ISO 27001 A.5.29 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

## 1. Quand déclencher le plan

- Une activité de niveau 1 est arrêtée depuis plus d'une heure, ou restera clairement arrêtée au-delà de son objectif de reprise
- Perte d'un site, d'une région d'hébergement ou d'un fournisseur clé
- Une cyberattaque est déclarée selon la procédure incidents (POL-03)
Le pilote de crise décide après un point avec la cellule de crise (BCM-05). La décision et l'heure sont notées dans le journal de décisions.

## 2. Ordre de reprise

| Niveau | Activité | Reprise sous | Perte de données acceptée | Mode dégradé | Responsable | Effectif minimum |
|---|---|---|---|---|---|---|
| T2 | Service client (application et API) | 4 h | 1 h | Page de statut, mode lecture seule si possible et messages proactifs aux clients clés | CEO (acting security lead) | [À COMPLÉTER] |
| T2 | Support client | 12 h | 24 h | Boîte partagée et réponses préparées | CEO (acting security lead) | [À COMPLÉTER] |
| T3 | Entraînement et mise en production des modèles | 36 h | 24 h | Continuer à servir le dernier modèle publié ; geler les nouvelles versions | CEO (acting security lead) | [À COMPLÉTER] |
| T4 | Facturation | 60 h | 24 h | Facturer en différé à partir de l'export des abonnements | CEO (acting security lead) | [À COMPLÉTER] |
| T4 | Développement produit | 60 h | 4 h | Travailler sur des copies locales ; pas de mise en production avant le retour de la chaîne | CEO (acting security lead) | [À COMPLÉTER] |
| T4 | Paie et RH | 60 h | 24 h | Reprendre la paie du mois précédent et corriger le mois suivant | CEO (acting security lead) | [À COMPLÉTER] |

## 3. Qui prévenir, et dans quel délai

D'abord le personnel, puis les clients et partenaires concernés, puis les autorités ci-dessous si l'événement est aussi un incident à déclarer.

| Référentiel | Destinataire | Quoi | Délai |
|---|---|---|---|
| RGPD | CNIL | Notification de la violation de données | 3 jours |
| RGPD | Personnes concernées | Information des personnes | Dans les meilleurs délais si le risque est élevé |
| AI Act | autorité nationale de surveillance du marché (à confirmer) | Incident grave sur un système à haut risque | 15 jours |
| Contrats | Clients et assureur | Vérifier les délais contractuels | Clauses de notification clients, police cyber |

## 4. Retour à la normale

- Chaque activité est revenue dans son objectif, les données sont vérifiées par rapport à la dernière copie saine et le pilote de crise clôt la crise
- Un retour d'expérience sous 10 jours ouvrés : ce qui a marché, ce qui n'a pas marché et les actions correctives (ISMS-09)

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Dirigeant (sécurité par intérim) |
| 1.0 | | Approuvé par la direction | |
