# Procédure de gestion des incidents

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| POL-03 | 0.1 | Projet | 2026-12-18 | Responsable sécurité | Direction | Interne | A.5.24, A.5.26, A.5.25, A.5.27, A.6.8 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.
## 1. Que signaler
Tout événement pouvant nuire à la confidentialité, l'intégrité ou la disponibilité de l'information : clic sur un hameçonnage, ordinateur perdu, accès inhabituel, données envoyées à la mauvaise personne, panne.

## 2. Première heure
1. Prévenir le responsable sécurité par téléphone et par e-mail. Ne rien supprimer.
2. Le responsable sécurité note l'heure de détection et ouvre une fiche dans le registre des incidents.
3. Contenir : isoler le poste ou le compte touché, conserver les journaux.

## 3. Gravité
- Faible : aucune donnée touchée, pas d'impact sur le service.
- Moyenne : impact limité sur les données ou le service.
- Élevée : données personnelles touchées, impact client ou service arrêté plus de 4 heures. La direction est prévenue immédiatement.

## 4. Qui prévenir, et dans quel délai
À compter de la détection. Vérifier le déclencheur exact avec le responsable sécurité.

| Délai | Qui | Quoi | Note |
|---|---|---|---|
| immédiat | votre banque acquéreuse | PCI DSS : Prévenir la banque acquéreuse | Si des données de cartes sont touchées : immédiatement, selon les règles des réseaux |
| 24 h | ACPR (et AMF pour les entreprises d'investissement) | DORA : Notification initiale | 4 h après la classification comme majeur, au plus tard 24 h après la détection |
| 72 h | CNIL | RGPD : Notification de la violation de données | Sauf si la violation est peu susceptible d'engendrer un risque |
| 4 j | ACPR (et AMF pour les entreprises d'investissement) | DORA : Rapport intermédiaire | 72 h après la notification initiale |
| 34 j | ACPR (et AMF pour les entreprises d'investissement) | DORA : Rapport final | 1 mois après le dernier rapport intermédiaire |

## 5. Après l'incident
Sous 10 jours ouvrés : cause, actions, enseignements, et mise à jour du registre des risques.

## Ce que l'auditeur demandera

| Exigence | Preuve attendue |
|---|---|
| A.5.24, A.5.26 | Registre des incidents avec heures, décisions et clôture |
| A.5.25 | Trace de qualification de chaque événement (incident ou non) |
| A.5.27 | Retour d'expérience après chaque incident majeur |
| A.6.8 | Preuve que les salariés savent signaler (formation, test) |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
