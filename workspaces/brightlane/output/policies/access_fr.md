# Politique de contrôle d'accès

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| POL-02 | 0.1 | Projet | 2026-12-18 | Dirigeant (sécurité par intérim) | Direction | Interne | A.5.15, A.5.18, A.8.2, A.8.5 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.
## 1. Principes
Les accès sont attribués selon le besoin d'en connaître et le moindre privilège. Chaque compte appartient à une personne nommée.

## 2. Arrivées, mobilités, départs
- L'accès est demandé par le manager et validé par le propriétaire du système.
- En cas de changement de poste, les accès devenus inutiles sont retirés sous 5 jours ouvrés.
- En cas de départ, tous les accès sont retirés le dernier jour.

## 3. Authentification
- L'authentification multifacteur est obligatoire pour les administrateurs, les accès distants et les consoles cloud (Google Cloud (Belgium region)).
- Mots de passe : au moins 14 caractères, pas de réutilisation, conservés dans le gestionnaire de mots de passe de l'entreprise.

## 4. Accès à privilèges
Les droits administrateur sont limités à des personnes nommées, utilisés uniquement pour l'administration et journalisés.

## 5. Revues
Les propriétaires revoient les accès tous les 6 mois (tous les 3 mois pour les administrateurs) et consignent les retraits.

## Ce que l'auditeur demandera

| Exigence | Preuve attendue |
|---|---|
| A.5.15, A.5.18 | Demandes d'accès validées par le manager, check-list de départ |
| A.5.18 | Revue des accès tous les 6 mois, signée par les propriétaires |
| A.8.2 | Liste des comptes administrateurs et de qui les a validés |
| A.8.5 | Rapport MFA de l'outil d'identité |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Dirigeant (sécurité par intérim) |
| 1.0 | | Approuvé par la direction | |
