# Import dans CISO Assistant: Velmora Payments

_2027-01-15 · fichiers générés par l’assistant_

Ces fichiers reprennent le format d'import documenté de CISO Assistant (outil GRC open source d'intuitem). Le client garde ainsi son SMSI dans un outil gratuit après la mission.

| Fichier | Lignes | Dans CISO Assistant |
|---|---|---|
| assets.csv | 12 | Assets |
| applied_controls.csv | 105 | Applied controls |
| evidences.csv | 66 | Evidences |
| audit_iso27001.csv | 73 | Audit (ISO/IEC 27001:2022) |

## Comment importer

1. Créer un dossier (domaine) et un périmètre pour le client, puis un audit sur le référentiel ISO/IEC 27001:2022.
2. Édition Pro : assistant d'import de données, un fichier à la fois, mode de conflit « Stop » pour un premier essai.
   Édition Community : passer par l'API (/api/data-wizard/) ou saisir les éléments ; l'assistant d'import graphique est réservé à Pro.
3. Pour l'audit : télécharger le modèle Excel du référentiel (Catalogue > Référentiels) et vérifier que les ref_id correspondent (ici A.5.1, 4.1…). Les lignes sans correspondance sont à reprendre à la main.
4. Les responsables sont des rôles (Responsable sécurité, CTO…) : les remplacer par les comptes utilisateurs de CISO Assistant.
5. Les preuves sont des fiches : les fichiers eux-mêmes restent chez le client et sont joints dans l'outil.

Correspondance des statuts : prouvé → compliant ; en place sans preuve, documenté, en cours → partially_compliant ; non commencé → non_compliant ; non applicable → not_applicable.
