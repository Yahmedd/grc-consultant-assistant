# Préparation à l’audit de certification : Velmora Payments

_ISO 27001 · date d'audit prévue 2027-06-01 · autocontrôle, pas la grille de l'organisme de certification_

**L'étape 1** examine les documents. **L'étape 2** vérifie que le SMSI fonctionne vraiment. Un point bloquant serait probablement une non-conformité majeure ; un point d'attention, une non-conformité mineure ou une observation.

- Étape 1 (documents): **Prêt** : 13/14 points validés, 0 bloquant(s), 1 point(s) d'attention
- Étape 2 (fonctionnement): **Pas encore** : 5/10 points validés, 1 bloquant(s), 4 point(s) d'attention

## Étape 1 : documents

| | Exigence | Point | À faire |
|---|---|---|---|
| ✅ | 4.3 | Périmètre du SMSI |  |
| ✅ | 4.1, 4.2 | Contexte et parties intéressées |  |
| ✅ | 5.2 | Politique de sécurité (PSSI) |  |
| ✅ | 6.1.2 | Méthode d'appréciation des risques (méthode du SMSI ou EBIOS RM) |  |
| ✅ | 6.1.3, 8.2, 8.3 | Registre des risques et plan de traitement |  |
| ✅ | 6.1.3 d | Déclaration d'applicabilité |  |
| ✅ | 6.2 | Objectifs de sécurité |  |
| ✅ | 7.5 | Registre des documents et gestion des versions |  |
| ✅ | A.5.24-A.5.26 | Procédure incidents |  |
| ✅ | A.5.15-A.5.18 | Politique de contrôle d'accès |  |
| ✅ | A.5.19-A.5.22 | Politique fournisseurs |  |
| ✅ | A.5.9 | Inventaire des actifs |  |
| ✅ | A.5.29, A.5.30 | Plan de continuité et plan de reprise informatique |  |
| ⚠️ | 7.5 | Aucun blanc dans les documents (6 trouvé(s)) | Compléter les marqueurs [À COMPLÉTER] avec les faits du client |

## Étape 2 : le SMSI en fonctionnement

| | Exigence | Point | À faire |
|---|---|---|---|
| ✅ | 9, 10 | SMSI en fonctionnement depuis 3 mois ou plus (11 à ce jour) |  |
| ✅ | 9.2 | Audit interne réalisé dans les 12 derniers mois |  |
| ✅ | 9.3 | Revue de direction tenue après l'audit interne |  |
| ✅ | 7.2, 7.3 | Sensibilisation réalisée et enregistrée |  |
| ⚠️ | A.5.30 | Exercice de continuité réalisé dans les 12 derniers mois | Réaliser l'exercice sur table (BCM-06) et l'enregistrer (type exercise) |
| ⚠️ | 8.1, 6.1.3 | Aucune exigence applicable non commencée (1 restante(s)) | Les lancer ou les justifier dans la DdA : A.8.28 |
| ⚠️ | 9.1 | Preuves de moins de 12 mois (25 expirée(s) à la date d'audit) | Renouveler : A.5.2, A.5.6, A.5.12, A.5.14, A.5.15, A.5.19, A.5.24, A.5.25 |
| ⚠️ | 6.1.3 | Aucune dérogation expirée | Renouveler ou clore : EX-01, EX-02 |
| ✅ | 10.2 | Aucune action urgente (P1) ISO 27001 en retard (0) |  |
| ⛔ | A.8.8 | Aucune faille exploitée restée ouverte sur les systèmes du client | Corriger et rescanner : Windows CLFS driver privilege escalation; Atlassian Confluence OGNL injection; Fortinet FortiOS SSL VPN improper authentication; Fortinet FortiOS SSL VPN path traversal |

Noter les approbations, l'audit interne, la revue de direction et les formations dans `isms_records.csv` (type, date, référence, par, notes).
