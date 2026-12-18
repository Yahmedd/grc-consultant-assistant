# Plan de continuité d'activité (PCA)

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| BCM-03 | 0.1 | Projet | 2027-01-15 | Responsable sécurité | Direction | Interne | ISO 22301 8.4, ISO 27001 A.5.29, DORA Art. 11 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

## 1. Quand déclencher le plan

- Une activité de niveau 1 est arrêtée depuis plus d'une heure, ou restera clairement arrêtée au-delà de son objectif de reprise
- Perte d'un site, d'une région d'hébergement ou d'un fournisseur clé
- Une cyberattaque est déclarée selon la procédure incidents (POL-03)
Le pilote de crise décide après un point avec la cellule de crise (BCM-05). La décision et l'heure sont notées dans le journal de décisions.

## 2. Ordre de reprise

| Niveau | Activité | Reprise sous | Perte de données acceptée | Mode dégradé | Responsable | Effectif minimum |
|---|---|---|---|---|---|---|
| T1 | Traitement des paiements | 2 h | 15 min | Basculer sur le chemin de secours ; mettre en file et rejouer ce qui n'a pas pu être traité | Head of Payments | 2 payment operators + 1 engineer on call |
| T1 | Surveillance de la fraude | 2 h | 1 h | Revue manuelle des paiements importants et plafonds abaissés jusqu'au retour de l'outil | Head of Risk | 1 fraud analyst |
| T2 | Règlement et rapprochement | 12 h | 1 h | Rapprocher à partir des relevés bancaires le lendemain matin | CFO | [À COMPLÉTER] |
| T2 | Support client | 12 h | 24 h | Ligne téléphonique, page de statut et réponses e-mail préparées | Head of Customer Care | [À COMPLÉTER] |
| T3 | Déclarations réglementaires | 36 h | 24 h | Préparer les déclarations à la main à partir d'exports | Head of Compliance | [À COMPLÉTER] |
| T3 | Entrée en relation (KYC) | 36 h | 24 h | Suspendre les nouvelles inscriptions et tenir une liste d'attente | Head of Compliance | [À COMPLÉTER] |
| T4 | Paie et RH | 60 h | 24 h | Reprendre la paie du mois précédent et corriger le mois suivant | HR Manager | [À COMPLÉTER] |

## 3. Qui prévenir, et dans quel délai

D'abord le personnel, puis les clients et partenaires concernés, puis les autorités ci-dessous si l'événement est aussi un incident à déclarer.

| Référentiel | Destinataire | Quoi | Délai |
|---|---|---|---|
| RGPD | CNIL | Notification de la violation de données | 3 jours |
| RGPD | Personnes concernées | Information des personnes | Dans les meilleurs délais si le risque est élevé |
| DORA | ACPR (et AMF pour les entreprises d'investissement) | Notification initiale | 24 h |
| DORA | ACPR (et AMF pour les entreprises d'investissement) | Rapport intermédiaire | 4 jours |
| DORA | ACPR (et AMF pour les entreprises d'investissement) | Rapport final | 34 jours |
| PCI DSS | votre banque acquéreuse | Prévenir la banque acquéreuse | Si des données de cartes sont touchées : immédiatement, selon les règles des réseaux |
| Contrats | Clients et assureur | Vérifier les délais contractuels | Clauses de notification clients, police cyber |

## 4. Retour à la normale

- Chaque activité est revenue dans son objectif, les données sont vérifiées par rapport à la dernière copie saine et le pilote de crise clôt la crise
- Un retour d'expérience sous 10 jours ouvrés : ce qui a marché, ce qui n'a pas marché et les actions correctives (ISMS-09)

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
