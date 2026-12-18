# Registre des risques et plan de traitement

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| ISMS-04 | 0.1 | Projet | 2027-01-15 | Dirigeant (sécurité par intérim) | Direction | Interne | ISO 27001 6.1.2, 6.1.3, 8.2, 8.3 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Scan de vulnérabilités du 2026-12-18 : 2 faille(s) exploitée(s) en ce moment trouvée(s) sur les hôtes du client ; la vraisemblance de R08 est relevée de deux niveaux. Voir output/scan_*.md.

10 risques pour ce profil. 6 restent élevés ou critiques après les mesures actuelles.

| ID | Menace | Actif | Avant | Après | Traitement | Action | Propriétaire |
|---|---|---|---|---|---|---|---|
| R01 | Un rançongiciel arrête les services principaux | AS-03 Hébergement : Google Cloud (Belgium region) | 12 Critique | 8 Élevé | Réduire | A.8.7 Protection contre les logiciels malveillants; A.5.30 Informatique prête à assurer la continuité après une perturbation | Dirigeant (sécurité par intérim) |
| R02 | Un hameçonnage permet de voler un compte salarié | AS-04 Messagerie et outils collaboratifs; AS-07 Salariés et savoir-faire | 9 Élevé | 6 Moyen | Réduire | A.6.3 Sensibilisation et formation du personnel; A.5.17 Protéger les secrets d'authentification (mots de passe, clés, jetons) | Dirigeant (sécurité par intérim) |
| R04 | Exposition de données personnelles de clients ou salariés | AS-01 Données clients; AS-02 Données salariés et RH | 8 Élevé | 8 Élevé | Réduire | A.5.34 Protéger les données personnelles et la vie privée (RGPD); A.8.11 Masquer ou anonymiser les données sensibles; A.5.12 Classer les données par niveau de sensibilité | Dirigeant (sécurité par intérim) |
| R05 | Une erreur de configuration cloud rend des données publiques | AS-03 Hébergement : Google Cloud (Belgium region) | 12 Critique | 12 Critique | Réduire | A.5.23 Sécurité des services cloud utilisés; A.8.9 Configurations sécurisées et documentées; A.8.32 Maîtriser les changements sur les systèmes | Dirigeant (sécurité par intérim) |
| R07 | Des salariés gardent plus d'accès que nécessaire | AS-03 Hébergement : Google Cloud (Belgium region); AS-04 Messagerie et outils collaboratifs | 8 Élevé | 8 Élevé | Réduire | A.5.15 Règles d'accès selon le besoin; A.5.18 Attribuer, revoir et retirer les droits d'accès; A.8.2 Limiter et contrôler les droits d'administration | Dirigeant (sécurité par intérim) |
| R08 | Une faille connue est exploitée avant d'être corrigée | AS-03 Hébergement : Google Cloud (Belgium region); AS-05 Ordinateurs portables et téléphones | 16 Critique | 16 Critique | Réduire | Corriger les failles exploitées trouvées par le scan (output/scan_*.md); A.8.8 Détecter et corriger les vulnérabilités techniques (correctifs); A.8.19 Contrôler les logiciels installés en production | Dirigeant (sécurité par intérim) |
| R09 | Service arrêté des heures sans restauration fonctionnelle | AS-03 Hébergement : Google Cloud (Belgium region) | 8 Élevé | 4 Moyen | Réduire | A.8.14 Systèmes redondants pour éviter un point de défaillance unique; A.5.29 Maintenir la sécurité pendant une crise ou une panne | Dirigeant (sécurité par intérim) |
| R10 | Un délai légal de notification est dépassé | AS-01 Données clients; AS-02 Données salariés et RH | 8 Élevé | 8 Élevé | Réduire | A.5.24 Se préparer à gérer les incidents (plan, rôles); A.5.26 Répondre aux incidents de sécurité; A.5.31 Connaître les lois, règlements et obligations contractuelles applicables | Dirigeant (sécurité par intérim) |
| R11 | Des données confidentielles copiées dans des outils d'IA | AS-06 Outils d'IA utilisés | 6 Moyen | 6 Moyen | Réduire | A.5.10 Règles d'usage des données et équipements de l'entreprise; A.5.12 Classer les données par niveau de sensibilité; A.6.3 Sensibilisation et formation du personnel | Dirigeant (sécurité par intérim) |
| R13 | Un ordinateur portable est perdu ou volé | AS-05 Ordinateurs portables et téléphones | 4 Moyen | 4 Moyen | Réduire | A.8.1 Sécuriser ordinateurs portables, téléphones et autres terminaux; A.7.9 Sécurité des appareils utilisés hors des locaux; A.8.24 Utiliser le chiffrement et gérer les clés | Dirigeant (sécurité par intérim) |

Le projet de déclaration d'applicabilité issu de l'analyse d'écarts liste chaque mesure de l'annexe A ; ce registre montre pourquoi chacune compte ici.

## Actifs
Issu de workspaces/<client>/assets.csv. Criticité de 1 à 3 en confidentialité, intégrité, disponibilité ; la plus haute augmente l'impact des risques liés.

| ID | Actif | Type | Propriétaire | C | I | D |
|---|---|---|---|---|---|---|
| AS-01 | Données clients | Information | Dirigeant (sécurité par intérim) | 3 | 3 | 2 |
| AS-02 | Données salariés et RH | Information | Dirigeant (sécurité par intérim) | 3 | 2 | 1 |
| AS-03 | Hébergement : Google Cloud (Belgium region) | Système | Dirigeant (sécurité par intérim) | 3 | 3 | 3 |
| AS-04 | Messagerie et outils collaboratifs | Système | Dirigeant (sécurité par intérim) | 2 | 2 | 2 |
| AS-05 | Ordinateurs portables et téléphones | Équipement | Dirigeant (sécurité par intérim) | 2 | 1 | 1 |
| AS-06 | Outils d'IA utilisés | Système | Dirigeant (sécurité par intérim) | 2 | 2 | 1 |
| AS-07 | Salariés et savoir-faire | Personnes | Dirigeant (sécurité par intérim) | 2 | 1 | 2 |

## Approbation du plan de traitement
La direction approuve le plan et les moyens nécessaires. Sans cette signature, le registre reste un projet.

| Nom | Fonction | Date | Signature |
|---|---|---|---|
|  | Direction générale |  |  |
|  | Dirigeant (sécurité par intérim) |  |  |

## Acceptation des risques résiduels
Chaque risque résiduel est accepté par son propriétaire. Les risques résiduels élevés ou critiques ne sont acceptés que par la direction, par écrit.

| ID | Niveau résiduel | Qui doit accepter | Nom | Date | Signature |
|---|---|---|---|---|---|
| R01 | Élevé | Direction |  |  |  |
| R02 | Moyen | Dirigeant (sécurité par intérim) |  |  |  |
| R04 | Élevé | Direction |  |  |  |
| R05 | Critique | Direction |  |  |  |
| R07 | Élevé | Direction |  |  |  |
| R08 | Critique | Direction |  |  |  |
| R09 | Moyen | Dirigeant (sécurité par intérim) |  |  |  |
| R10 | Élevé | Direction |  |  |  |
| R11 | Moyen | Dirigeant (sécurité par intérim) |  |  |  |
| R13 | Moyen | Dirigeant (sécurité par intérim) |  |  |  |

## Versions
| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l'assistant | Dirigeant (sécurité par intérim) |
| 1.0 |  | Approuvé par la direction |  |
