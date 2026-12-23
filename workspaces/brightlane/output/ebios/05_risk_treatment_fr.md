# EBIOS RM : Traitement du risque

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| EBIOS-05 | 0.1 | Projet | 2026-12-18 | Dirigeant (sécurité par intérim) | Direction | Interne | Atelier 5 EBIOS RM, ISO 27001 6.1.3, 8.3 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Chaque scénario opérationnel devient un risque, placé selon sa gravité (G) et sa vraisemblance (V). Règle retenue ici : inacceptable quand une gravité 4 rencontre une vraisemblance 3 ou plus, ou une gravité 3 ou plus une vraisemblance 4 ; à réduire quand gravité × vraisemblance vaut 6 ou plus ; acceptable sinon. La direction confirme cette règle avec l'appétence au risque.

Niveaux avant et après traitement, échéances et responsables : [À CONFIRMER en atelier].

## Cartographie des risques avant traitement

| Gravité \ Vraisemblance | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 |   | RS1, RS3 | RS4 | RS2 |
| G3 |   |   |   |   |
| G2 |   |   |   |   |
| G1 |   |   |   |   |

## Cartographie des risques après traitement

| Gravité \ Vraisemblance | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| G4 | RS1, RS4 |   |   |   |
| G3 | RS3 | RS2 |   |   |
| G2 |   |   |   |   |
| G1 |   |   |   |   |

## Risques

| ID | Scénario | Avant | Mesures à ajouter | Après | Risques SMSI |
|---|---|---|---|---|---|
| RS1 | Le concurrent vole les poids des modèles via un compte cloud ou de dépôt de code dérobé | G4 V2 À réduire | M01, M02, M03, M04 | G4 V1 Acceptable | R02, R05 |
| RS2 | Le groupe exploite une faille d'un service exposé, copie des données puis menace de les publier | G4 V4 Inacceptable | M01, M03, M06, M07 | G3 V2 À réduire | R08, R01, R04 |
| RS3 | L'attaquant introduit du code malveillant par la chaîne d'intégration ou un modèle open source piégé, qui arrive chez les clients | G4 V2 À réduire | M02, M05, M08 | G3 V1 Acceptable | R12, R06 |
| RS4 | Un salarié sur le départ copie modèles et code vers un compte personnel | G4 V3 Inacceptable | M04, M05, M09, M10 | G4 V1 Acceptable | R07 |

## Plan de traitement

Les mesures déjà prouvées dans le registre sont maintenues ; les autres reçoivent une échéance (90 jours si elles traitent plusieurs risques, 180 sinon). La correction des failles suit le délai du scan ou de la veille quand des attaquants exploitent déjà une faille ouverte.

| ID | Mesure | ISO 27001 annexe A | Traite | Statut | Échéance | Responsable |
|---|---|---|---|---|---|---|
| M01 | Authentification multifacteur sur tout accès distant, administrateur et cloud | A.8.5 Authentification forte (MFA, mots de passe, clés); A.5.17 Protéger les secrets d'authentification (mots de passe, clés, jetons) | RS1, RS2 | En cours | 2027-03-18 | Dirigeant (sécurité par intérim) |
| M02 | Secrets hors du code, jetons de courte durée, détection de secrets | A.5.17 Protéger les secrets d'authentification (mots de passe, clés, jetons); A.8.4 Contrôler l'accès au code source | RS1, RS3 | En cours | 2027-03-18 | Dirigeant (sécurité par intérim) |
| M03 | Stockage cloud privé par défaut et configuration vérifiée automatiquement | A.8.9 Configurations sécurisées et documentées; A.5.23 Sécurité des services cloud utilisés | RS1, RS2 | En cours | 2027-03-18 | Dirigeant (sécurité par intérim) |
| M04 | Journaux centralisés des accès aux données et systèmes sensibles, avec alertes | A.8.15 Enregistrer les événements dans des journaux; A.8.16 Surveiller systèmes et réseaux pour détecter les anomalies | RS1, RS4 | En cours | 2027-03-18 | Dirigeant (sécurité par intérim) |
| M05 | Moindre privilège et revue des accès chaque trimestre | A.5.15 Règles d'accès selon le besoin; A.5.18 Attribuer, revoir et retirer les droits d'accès; A.8.2 Limiter et contrôler les droits d'administration | RS3, RS4 | En cours | 2027-03-18 | Dirigeant (sécurité par intérim) |
| M06 | Corriger les systèmes exposés dans le délai fixé par la veille et scanner chaque semaine | A.8.8 Détecter et corriger les vulnérabilités techniques (correctifs); A.8.19 Contrôler les logiciels installés en production | RS2 | Prouvée sur le papier, mais des failles exploitées restent ouvertes : les corriger | 2026-12-21 | Dirigeant (sécurité par intérim) |
| M07 | Sauvegardes hors ligne et non modifiables, restauration testée chaque trimestre | A.8.13 Sauvegardes et tests de restauration; A.5.30 Informatique prête à assurer la continuité après une perturbation | RS2 | En cours | 2027-06-16 | Dirigeant (sécurité par intérim) |
| M08 | Versions signées ; dépendances et modèles externes vérifiés avant livraison ; branches protégées | A.8.28 Écrire du code sécurisé; A.8.32 Maîtriser les changements sur les systèmes; A.5.21 Sécurité de la chaîne d'approvisionnement matériel et logiciel | RS3 | En cours | 2027-06-16 | Dirigeant (sécurité par intérim) |
| M09 | Procédure de départ : accès retirés le jour même, matériel restitué | A.5.11 Récupérer le matériel de l'entreprise au départ des personnes; A.6.5 Obligations qui continuent après un départ ou un changement de poste; A.5.18 Attribuer, revoir et retirer les droits d'accès | RS4 | En cours | 2027-06-16 | Dirigeant (sécurité par intérim) |
| M10 | Bloquer l'envoi vers des espaces cloud personnels et alerter sur les gros exports | A.8.12 Prévenir les fuites de données; A.8.16 Surveiller systèmes et réseaux pour détecter les anomalies | RS4 | En cours | 2027-06-16 | Dirigeant (sécurité par intérim) |

## Risques résiduels

Ce qui reste une fois le plan réalisé. Chaque risque résiduel a un propriétaire qui l'accepte par écrit ou demande des mesures supplémentaires.

| ID | Risque résiduel | Niveau | Propriétaire | Accepté par (nom, date) |
|---|---|---|---|---|
| RS1 | Le concurrent vole les poids des modèles via un compte cloud ou de dépôt de code dérobé | G4 V1 Acceptable [À CONFIRMER en atelier] | Dirigeant (sécurité par intérim) |  |
| RS2 | Le groupe exploite une faille d'un service exposé, copie des données puis menace de les publier | G3 V2 À réduire [À CONFIRMER en atelier] | Dirigeant (sécurité par intérim) |  |
| RS3 | L'attaquant introduit du code malveillant par la chaîne d'intégration ou un modèle open source piégé, qui arrive chez les clients | G3 V1 Acceptable [À CONFIRMER en atelier] | Dirigeant (sécurité par intérim) |  |
| RS4 | Un salarié sur le départ copie modèles et code vers un compte personnel | G4 V1 Acceptable [À CONFIRMER en atelier] | Dirigeant (sécurité par intérim) |  |

Les mêmes risques figurent dans le registre des risques du SMSI (colonne Risques SMSI). Garder les deux alignés : le registre sert au suivi courant, cette analyse en donne les raisons.

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Dirigeant (sécurité par intérim) |
| 1.0 | | Approuvé par la direction | |
