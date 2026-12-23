# Préparation à l’audit de certification : Brightlane AI

_ISO 27001 · date d'audit prévue 2027-09-01 · autocontrôle, pas la grille de l'organisme de certification_

**L'étape 1** examine les documents. **L'étape 2** vérifie que le SMSI fonctionne vraiment. Un point bloquant serait probablement une non-conformité majeure ; un point d'attention, une non-conformité mineure ou une observation.

- Étape 1 (documents): **Pas encore** : 9/14 points validés, 4 bloquant(s), 1 point(s) d'attention
- Étape 2 (fonctionnement): **Pas encore** : 2/10 points validés, 5 bloquant(s), 3 point(s) d'attention

## Étape 1 : documents

| | Exigence | Point | À faire |
|---|---|---|---|
| ⛔ | 4.3 | Périmètre du SMSI | La faire approuver et noter l'approbation (ISMS-01) dans isms_records.csv |
| ✅ | 4.1, 4.2 | Contexte et parties intéressées |  |
| ⛔ | 5.2 | Politique de sécurité (PSSI) | La faire approuver et noter l'approbation (POL-01) dans isms_records.csv |
| ✅ | 6.1.2 | Méthode d'appréciation des risques (méthode du SMSI ou EBIOS RM) |  |
| ⛔ | 6.1.3, 8.2, 8.3 | Appréciation et plan de traitement des risques (EBIOS RM) | Faire approuver par la direction le traitement et les risques résiduels EBIOS RM (EBIOS-05), ou le registre des risques (ISMS-04), et noter l'approbation dans isms_records.csv |
| ⛔ | 6.1.3 d | Déclaration d'applicabilité | Justifier pourquoi ces mesures ne s'appliquent pas : A.8.30 |
| ✅ | 6.2 | Objectifs de sécurité |  |
| ✅ | 7.5 | Registre des documents et gestion des versions |  |
| ✅ | A.5.24-A.5.26 | Procédure incidents |  |
| ✅ | A.5.15-A.5.18 | Politique de contrôle d'accès |  |
| ✅ | A.5.19-A.5.22 | Politique fournisseurs |  |
| ✅ | A.5.9 | Inventaire des actifs |  |
| ✅ | A.5.29, A.5.30 | Plan de continuité et plan de reprise informatique |  |
| ⚠️ | 7.5 | Aucun blanc dans les documents (7 trouvé(s)) | Compléter les marqueurs [À COMPLÉTER] avec les faits du client |

## Étape 2 : le SMSI en fonctionnement

| | Exigence | Point | À faire |
|---|---|---|---|
| ⛔ | 9, 10 | SMSI en fonctionnement depuis 3 mois ou plus (0 à ce jour) | Faire tourner le SMSI dès maintenant ; prévoir l'audit au moins 3 mois après l'approbation de la politique et du périmètre |
| ⛔ | 9.2 | Audit interne réalisé dans les 12 derniers mois | Réaliser l'audit interne complet prévu au programme (07) et l'enregistrer |
| ⛔ | 9.3 | Revue de direction tenue après l'audit interne | Tenir la revue de direction (08) avec les résultats de l'audit interne et l'enregistrer |
| ⚠️ | 7.2, 7.3 | Sensibilisation réalisée et enregistrée | Réaliser la formation prévue (06) et garder la feuille de présence |
| ⚠️ | A.5.30 | Exercice de continuité réalisé dans les 12 derniers mois | Réaliser l'exercice sur table (BCM-06) et l'enregistrer (type exercise) |
| ⛔ | 8.1, 6.1.3 | Aucune exigence applicable non commencée (50 restante(s)) | Les lancer ou les justifier dans la DdA : 4.4, 6.1.1, 6.1.2, 6.1.3, 6.2, 6.3, 7.1, 7.3 |
| ✅ | 9.1 | Preuves de moins de 12 mois (0 expirée(s) à la date d'audit) |  |
| ✅ | 6.1.3 | Aucune dérogation expirée |  |
| ⚠️ | 10.2 | Aucune action urgente (P1) ISO 27001 en retard (26) | Les clore ou noter pourquoi elles ont glissé : 4.1, 4.2, 4.3, 4.4, 5.1, 5.2, 5.3, 6.1.1 |
| ⛔ | A.8.8 | Aucune faille exploitée restée ouverte sur les systèmes du client | Corriger et rescanner : GitLab account takeover via password reset; Linux kernel Dirty COW privilege escalation |

Noter les approbations, l'audit interne, la revue de direction et les formations dans `isms_records.csv` (type, date, référence, par, notes).
