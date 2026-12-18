# Registre des risques et plan de traitement

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| ISMS-04 | 0.1 | Projet | 2027-01-15 | Responsable sécurité | Direction | Interne | ISO 27001 6.1.2, 6.1.3, 8.2, 8.3 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Scan de vulnérabilités du 2026-12-18 : 5 faille(s) exploitée(s) en ce moment trouvée(s) sur les hôtes du client ; la vraisemblance de R08 est relevée de deux niveaux et celle de R01 (rançongiciel) d'un niveau. Voir output/scan_*.md.

15 risques pour ce profil. 4 restent élevés ou critiques après les mesures actuelles.

| ID | Menace | Actif | Avant | Après | Traitement | Action | Propriétaire |
|---|---|---|---|---|---|---|---|
| R01 | Un rançongiciel arrête les services principaux | AS-04 Hébergement : AWS (Paris region); AS-05 Hébergement : OVHcloud | 16 Critique | 12 Critique | Réduire | Appliquer les correctifs listés par la veille menaces; A.5.30 Informatique prête à assurer la continuité après une perturbation | Responsable sécurité |
| R02 | Un hameçonnage permet de voler un compte salarié | AS-06 Messagerie et outils collaboratifs; AS-12 Salariés et savoir-faire | 9 Élevé | 6 Moyen | Réduire | A.6.3 Sensibilisation et formation du personnel; A.5.17 Protéger les secrets d'authentification (mots de passe, clés, jetons) | Responsable sécurité |
| R03 | Vol de données de cartes dans les systèmes de paiement | AS-03 Données de cartes | 8 Élevé | 4 Moyen | Réduire | A.8.12 Prévenir les fuites de données | Responsable sécurité |
| R04 | Exposition de données personnelles de clients ou salariés | AS-01 Données clients; AS-02 Données salariés et RH | 8 Élevé | 4 Moyen | Réduire | A.8.11 Masquer ou anonymiser les données sensibles | Responsable sécurité |
| R05-1 | Une erreur de configuration cloud rend des données publiques | AS-04 Hébergement : AWS (Paris region) | 12 Critique | 8 Élevé | Réduire | A.5.23 Sécurité des services cloud utilisés | Responsable sécurité |
| R05-2 | Une erreur de configuration cloud rend des données publiques | AS-05 Hébergement : OVHcloud | 12 Critique | 8 Élevé | Réduire | A.5.23 Sécurité des services cloud utilisés | Responsable sécurité |
| R06-1 | Un fournisseur clé tombe en panne ou est piraté | AS-09 Nimbus Hosting | 6 Moyen | 3 Faible | Accepter | Mesures en place, poursuivre le suivi | Responsable sécurité |
| R06-2 | Un fournisseur clé tombe en panne ou est piraté | AS-10 Clarivo HR | 6 Moyen | 3 Faible | Accepter | Mesures en place, poursuivre le suivi | Responsable sécurité |
| R06-3 | Un fournisseur clé tombe en panne ou est piraté | AS-11 Sendora | 6 Moyen | 3 Faible | Accepter | Mesures en place, poursuivre le suivi | Responsable sécurité |
| R07 | Des salariés gardent plus d'accès que nécessaire | AS-04 Hébergement : AWS (Paris region); AS-05 Hébergement : OVHcloud; AS-06 Messagerie et outils collaboratifs | 8 Élevé | 4 Moyen | Accepter | Mesures en place, poursuivre le suivi | Responsable sécurité |
| R08 | Une faille connue est exploitée avant d'être corrigée | AS-04 Hébergement : AWS (Paris region); AS-05 Hébergement : OVHcloud; AS-07 Ordinateurs portables et téléphones | 16 Critique | 8 Élevé | Réduire | Corriger les failles exploitées trouvées par le scan (output/scan_*.md) | Responsable sécurité |
| R09 | Service arrêté des heures sans restauration fonctionnelle | AS-04 Hébergement : AWS (Paris region); AS-05 Hébergement : OVHcloud | 8 Élevé | 4 Moyen | Réduire | A.8.14 Systèmes redondants pour éviter un point de défaillance unique | Responsable sécurité |
| R10 | Un délai légal de notification est dépassé | AS-01 Données clients; AS-02 Données salariés et RH | 8 Élevé | 4 Moyen | Accepter | Mesures en place, poursuivre le suivi | Responsable sécurité |
| R11 | Des données confidentielles copiées dans des outils d'IA | AS-08 Outils d'IA utilisés | 6 Moyen | 4 Moyen | Réduire | A.6.3 Sensibilisation et formation du personnel | Responsable sécurité |
| R13 | Un ordinateur portable est perdu ou volé | AS-07 Ordinateurs portables et téléphones | 4 Moyen | 2 Faible | Accepter | A.7.9 Sécurité des appareils utilisés hors des locaux | Responsable sécurité |

Le projet de déclaration d'applicabilité issu de l'analyse d'écarts liste chaque mesure de l'annexe A ; ce registre montre pourquoi chacune compte ici.

## Actifs
Issu de workspaces/<client>/assets.csv. Criticité de 1 à 3 en confidentialité, intégrité, disponibilité ; la plus haute augmente l'impact des risques liés.

| ID | Actif | Type | Propriétaire | C | I | D |
|---|---|---|---|---|---|---|
| AS-01 | Données clients | Information | Responsable sécurité | 3 | 3 | 2 |
| AS-02 | Données salariés et RH | Information | Responsable sécurité | 3 | 2 | 1 |
| AS-03 | Données de cartes | Information | Responsable sécurité | 3 | 3 | 2 |
| AS-04 | Hébergement : AWS (Paris region) | Système | Responsable sécurité | 3 | 3 | 3 |
| AS-05 | Hébergement : OVHcloud | Système | Responsable sécurité | 3 | 3 | 3 |
| AS-06 | Messagerie et outils collaboratifs | Système | Responsable sécurité | 2 | 2 | 2 |
| AS-07 | Ordinateurs portables et téléphones | Équipement | Responsable sécurité | 2 | 1 | 1 |
| AS-08 | Outils d'IA utilisés | Système | Responsable sécurité | 2 | 2 | 1 |
| AS-09 | Nimbus Hosting | Fournisseur | Responsable sécurité | 2 | 2 | 2 |
| AS-10 | Clarivo HR | Fournisseur | Responsable sécurité | 2 | 2 | 2 |
| AS-11 | Sendora | Fournisseur | Responsable sécurité | 2 | 2 | 2 |
| AS-12 | Salariés et savoir-faire | Personnes | Responsable sécurité | 2 | 1 | 2 |

## Approbation du plan de traitement
La direction approuve le plan et les moyens nécessaires. Sans cette signature, le registre reste un projet.

| Nom | Fonction | Date | Signature |
|---|---|---|---|
|  | Direction générale |  |  |
|  | Responsable sécurité |  |  |

## Acceptation des risques résiduels
Chaque risque résiduel est accepté par son propriétaire. Les risques résiduels élevés ou critiques ne sont acceptés que par la direction, par écrit.

| ID | Niveau résiduel | Qui doit accepter | Nom | Date | Signature |
|---|---|---|---|---|---|
| R01 | Critique | Direction |  |  |  |
| R02 | Moyen | Responsable sécurité |  |  |  |
| R03 | Moyen | Responsable sécurité |  |  |  |
| R04 | Moyen | Responsable sécurité |  |  |  |
| R05-1 | Élevé | Direction |  |  |  |
| R05-2 | Élevé | Direction |  |  |  |
| R06-1 | Faible | Responsable sécurité |  |  |  |
| R06-2 | Faible | Responsable sécurité |  |  |  |
| R06-3 | Faible | Responsable sécurité |  |  |  |
| R07 | Moyen | Responsable sécurité |  |  |  |
| R08 | Élevé | Direction |  |  |  |
| R09 | Moyen | Responsable sécurité |  |  |  |
| R10 | Moyen | Responsable sécurité |  |  |  |
| R11 | Moyen | Responsable sécurité |  |  |  |
| R13 | Faible | Responsable sécurité |  |  |  |

## Versions
| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l'assistant | Responsable sécurité |
| 1.0 |  | Approuvé par la direction |  |
