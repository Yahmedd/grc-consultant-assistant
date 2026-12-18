# Politique de sécurité des fournisseurs

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| POL-04 | 0.1 | Projet | 2026-12-18 | Responsable sécurité | Direction | Interne | A.5.19, A.5.20, A.5.22, A.5.21 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.
## 1. Périmètre
Tout fournisseur qui accède aux informations ou aux systèmes de Velmora Payments. Fournisseurs critiques aujourd'hui : Nimbus Hosting, Clarivo HR, Sendora.

## 2. Avant signature
- Classer le fournisseur : niveau 1 (données ou service critiques), niveau 2, niveau 3.
- Niveaux 1 et 2 : questionnaire de sécurité et preuves (certificat, rapport SOC 2 ou audit).
- Les contrats prévoient confidentialité, mesures de sécurité, notification des incidents, droit d'audit et réversibilité.
- Contrats TIC des fonctions critiques : clauses DORA (art. 30), inscription au registre d'information, plan de sortie testé.

## 3. Pendant le contrat
Les fournisseurs de niveau 1 sont revus chaque année, ceux de niveau 2 tous les deux ans. Les risques identifiés vont dans le registre des risques fournisseurs.

## 4. Fin de contrat
Les accès sont retirés et les données restituées ou supprimées, avec confirmation écrite.

## Ce que l'auditeur demandera

| Exigence | Preuve attendue |
|---|---|
| A.5.19, A.5.20 | Liste des fournisseurs avec niveau et clauses de sécurité signées |
| A.5.22 | Revue annuelle des fournisseurs clés (questionnaire, certificat) |
| A.5.21 | Contacts incident des fournisseurs, testés |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
