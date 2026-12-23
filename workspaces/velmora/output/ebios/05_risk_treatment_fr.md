# EBIOS RM : Traitement du risque

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| EBIOS-05 | 0.1 | Projet | 2026-12-18 | Responsable sécurité | Direction | Interne | Atelier 5 EBIOS RM, ISO 27001 6.1.3, 8.3 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Chaque scénario opérationnel devient un risque, placé selon sa gravité (G) et sa vraisemblance (V). Règle retenue ici : inacceptable quand une gravité 4 rencontre une vraisemblance 3 ou plus, ou une gravité 3 ou plus une vraisemblance 4 ; à réduire quand gravité × vraisemblance vaut 6 ou plus ; acceptable sinon. La direction confirme cette règle avec l'appétence au risque.

Niveaux avant et après traitement, échéances et responsables : [À CONFIRMER en atelier].

## Cartographie des risques avant traitement

| Gravité \ Vraisemblance | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 |   | RS3, RS4 |   | RS1, RS2 |
| G3 |   |   |   |   |
| G2 |   |   |   |   |
| G1 |   |   |   |   |

## Cartographie des risques après traitement

| Gravité \ Vraisemblance | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 | RS3, RS4 | RS1 |   |   |
| G3 |   | RS2 |   |   |
| G2 |   |   |   |   |
| G1 |   |   |   |   |

## Risques

| ID | Scénario | Avant | Mesures à ajouter | Après | Risques SMSI |
|---|---|---|---|---|---|
| RS1 | Le groupe atteint les données de cartes via un hébergeur ou un accès distant exposé, puis les exfiltre | G4 V4 Inacceptable | M01, M02 | G4 V2 À réduire | R03, R06 |
| RS2 | Le groupe entre par un équipement exposé non corrigé, puis chiffre les systèmes de paiement et leurs sauvegardes | G4 V4 Inacceptable | M01, M02, M03 | G3 V2 À réduire | R08, R01, R09 |
| RS3 | Le réseau recrute ou piège un salarié pour modifier des ordres de paiement et désactiver les règles anti-fraude | G4 V2 À réduire | M04 | G4 V1 Acceptable | R02, R07 |
| RS4 | Un salarié exporte les données d'identité des clients et les revend | G4 V2 À réduire | M05, M06 | G4 V1 Acceptable | R04, R07 |

## Plan de traitement

Les mesures déjà prouvées dans le registre sont maintenues ; les autres reçoivent une échéance (90 jours si elles traitent plusieurs risques, 180 sinon). La correction des failles suit le délai du scan ou de la veille quand des attaquants exploitent déjà une faille ouverte.

| ID | Mesure | ISO 27001 annexe A | Traite | Statut | Échéance | Responsable |
|---|---|---|---|---|---|---|
| M01 | Authentification multifacteur sur tout accès distant, administrateur et cloud | A.8.5 Authentification forte (MFA, mots de passe, clés); A.5.17 Protéger les secrets d'authentification (mots de passe, clés, jetons) | RS1, RS2 | En cours | 2027-03-18 | Responsable sécurité |
| M02 | Corriger les systèmes exposés dans le délai fixé par la veille et scanner chaque semaine | A.8.8 Détecter et corriger les vulnérabilités techniques (correctifs); A.8.19 Contrôler les logiciels installés en production | RS1, RS2 | Prouvée sur le papier, mais des failles exploitées restent ouvertes : les corriger | 2026-12-21 | Responsable sécurité |
| M03 | Sauvegardes hors ligne et non modifiables, restauration testée chaque trimestre | A.8.13 Sauvegardes et tests de restauration; A.5.30 Informatique prête à assurer la continuité après une perturbation | RS2 | En cours | 2027-06-16 | Responsable sécurité |
| M04 | Sensibilisation à l'hameçonnage et bouton de signalement en un clic | A.6.3 Sensibilisation et formation du personnel | RS3 | En cours | 2027-06-16 | Responsable sécurité |
| M05 | Bloquer l'envoi vers des espaces cloud personnels et alerter sur les gros exports | A.8.12 Prévenir les fuites de données; A.8.16 Surveiller systèmes et réseaux pour détecter les anomalies | RS4 | En cours | 2027-06-16 | Responsable sécurité |
| M06 | Procédure de départ : accès retirés le jour même, matériel restitué | A.5.11 Récupérer le matériel de l'entreprise au départ des personnes; A.6.5 Obligations qui continuent après un départ ou un changement de poste; A.5.18 Attribuer, revoir et retirer les droits d'accès | RS4 | En cours | 2027-06-16 | Responsable sécurité |
| M07 | Moindre privilège et revue des accès chaque trimestre | A.5.15 Règles d'accès selon le besoin; A.5.18 Attribuer, revoir et retirer les droits d'accès; A.8.2 Limiter et contrôler les droits d'administration | RS3, RS4 | En place (prouvée) | - | Responsable sécurité |
| M08 | Isoler la zone des données de cartes et les chemins d'administration | A.8.22 Séparer les réseaux en zones; A.8.20 Sécuriser les réseaux | RS1 | En place (prouvée) | - | Responsable sécurité |
| M09 | Chiffrer les données de cartes et clients, clés conservées à part | A.8.24 Utiliser le chiffrement et gérer les clés | RS1 | En place (prouvée) | - | Responsable sécurité |
| M10 | Clauses de sécurité, droit d'audit et revue annuelle des fournisseurs clés | A.5.19 Gérer les risques de sécurité liés aux fournisseurs; A.5.20 Clauses de sécurité dans les contrats fournisseurs; A.5.22 Suivre les fournisseurs dans le temps et gérer les changements de service | RS1 | En place (prouvée) | - | Responsable sécurité |
| M11 | Détection sur les postes et serveurs, alertes traitées jour et nuit | A.8.7 Protection contre les logiciels malveillants; A.8.16 Surveiller systèmes et réseaux pour détecter les anomalies | RS2 | En place (prouvée) | - | Responsable sécurité |
| M12 | Double validation des modifications de paiements et des règles anti-fraude | A.5.3 Personne ne maîtrise seul une tâche sensible de bout en bout; A.8.32 Maîtriser les changements sur les systèmes | RS3 | En place (prouvée) | - | Responsable sécurité |
| M13 | Journaux centralisés des accès aux données et systèmes sensibles, avec alertes | A.8.15 Enregistrer les événements dans des journaux; A.8.16 Surveiller systèmes et réseaux pour détecter les anomalies | RS3 | En place (prouvée) | - | Responsable sécurité |

## Risques résiduels

Ce qui reste une fois le plan réalisé. Chaque risque résiduel a un propriétaire qui l'accepte par écrit ou demande des mesures supplémentaires.

| ID | Risque résiduel | Niveau | Propriétaire | Accepté par (nom, date) |
|---|---|---|---|---|
| RS1 | Le groupe atteint les données de cartes via un hébergeur ou un accès distant exposé, puis les exfiltre | G4 V2 À réduire [À CONFIRMER en atelier] | Responsable sécurité |  |
| RS2 | Le groupe entre par un équipement exposé non corrigé, puis chiffre les systèmes de paiement et leurs sauvegardes | G3 V2 À réduire [À CONFIRMER en atelier] | Responsable des paiements |  |
| RS3 | Le réseau recrute ou piège un salarié pour modifier des ordres de paiement et désactiver les règles anti-fraude | G4 V1 Acceptable [À CONFIRMER en atelier] | Responsable des paiements |  |
| RS4 | Un salarié exporte les données d'identité des clients et les revend | G4 V1 Acceptable [À CONFIRMER en atelier] | Responsable sécurité |  |

Les mêmes risques figurent dans le registre des risques du SMSI (colonne Risques SMSI). Garder les deux alignés : le registre sert au suivi courant, cette analyse en donne les raisons.

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
