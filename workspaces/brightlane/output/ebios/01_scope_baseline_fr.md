# EBIOS RM : Cadrage et socle de sécurité

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| EBIOS-01 | 0.1 | Projet | 2026-12-18 | Dirigeant (sécurité par intérim) | Direction | Interne | Atelier 1 EBIOS RM, ISO 27001 4.3, 6.1.2 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

EBIOS Risk Manager est la méthode d'analyse de risque publiée par l'ANSSI. Elle se déroule en cinq ateliers : ce qu'il faut protéger et son niveau de protection actuel (1), qui attaquerait et pourquoi (2), par quels partenaires et fournisseurs passerait l'attaque (3), comment elle se déroulerait étape par étape (4), et ce que l'on décide pour chaque risque (5). Le résultat tient lieu d'appréciation des risques ISO 27001 (exigences 6.1.2 et 8.2).

Ceci est un projet construit à partir des fichiers du client. Chaque valeur marquée [À CONFIRMER en atelier] est une proposition à discuter avec les personnes concernées ; l'analyse n'est définitive qu'une fois confirmée en atelier et les risques résiduels signés par la direction.

## Missions

- Fournir un service d'IA fiable aux clients professionnels
- Garder confidentiels les données clients et les modèles entraînés
- Livrer des mises à jour produit auxquelles les clients peuvent se fier

## Valeurs métier et biens supports

Les valeurs métier sont les activités de la BIA et les informations dont vit l'entreprise. Les biens supports viennent de assets.csv.

| ID | Nature | Valeur métier | Responsable | Biens supports | Statut |
|---|---|---|---|---|---|
| BV-SVC | Processus | Service client (application et API) | Dirigeant (sécurité par intérim) | AS-01 Données clients; AS-03 Hébergement : Google Cloud (région Belgique); AS-06 Outils d'IA utilisés; AS-07 Salariés et savoir-faire | [À CONFIRMER en atelier] |
| BV-SUP | Processus | Support client | Dirigeant (sécurité par intérim) | AS-04 Messagerie et outils collaboratifs; AS-05 Ordinateurs portables et téléphones; AS-07 Salariés et savoir-faire | [À CONFIRMER en atelier] |
| BV-MOD | Processus | Entraînement et mise en production des modèles | Dirigeant (sécurité par intérim) | AS-03 Hébergement : Google Cloud (région Belgique); AS-06 Outils d'IA utilisés; AS-07 Salariés et savoir-faire | [À CONFIRMER en atelier] |
| BV-BIL | Processus | Facturation | Dirigeant (sécurité par intérim) | AS-01 Données clients; AS-04 Messagerie et outils collaboratifs | [À CONFIRMER en atelier] |
| BV-DEV | Processus | Développement produit | Dirigeant (sécurité par intérim) | AS-03 Hébergement : Google Cloud (région Belgique); AS-05 Ordinateurs portables et téléphones; AS-07 Salariés et savoir-faire | [À CONFIRMER en atelier] |
| BV-HR | Processus | Paie et RH | Dirigeant (sécurité par intérim) | AS-02 Données salariés et RH; AS-07 Salariés et savoir-faire | [À CONFIRMER en atelier] |
| BV-MODEL | Information | Modèles entraînés et leurs poids | Dirigeant (sécurité par intérim) | AS-06 Outils d'IA utilisés; AS-03 Hébergement : Google Cloud (région Belgique) | [À CONFIRMER en atelier] |
| BV-DATA | Information | Données clients et données d'entraînement | Dirigeant (sécurité par intérim) | AS-01 Données clients; AS-03 Hébergement : Google Cloud (région Belgique) | [À CONFIRMER en atelier] |
| BV-CODE | Information | Code source et chaîne de mise en production | Dirigeant (sécurité par intérim) | AS-03 Hébergement : Google Cloud (région Belgique); AS-05 Ordinateurs portables et téléphones | [À CONFIRMER en atelier] |

## Événements redoutés

La gravité part du modèle sectoriel, puis prend la plus haute valeur entre l'impact BIA de l'activité et l'impact du risque correspondant dans le registre du SMSI.

| ID | Valeur métier | Critère | Événement redouté | Impacts | Gravité | Fondée sur | Statut |
|---|---|---|---|---|---|---|---|
| FE1 | BV-SVC | Disponibilité | Service et API indisponibles pour les clients | Pénalités contractuelles, départ de clients clés | G4 | modèle 3, BIA SVC 4, risque SMSI R01 4 | [À CONFIRMER en atelier] |
| FE2 | BV-MODEL | Confidentialité | Poids des modèles entraînés copiés par un concurrent | Perte du principal avantage concurrentiel et de la confiance des investisseurs | G4 | modèle 4, risque SMSI R05 4 | [À CONFIRMER en atelier] |
| FE3 | BV-DATA | Confidentialité | Fuite de données clients ou de données d'entraînement | Notification RGPD, départ des clients grands comptes, réclamations | G4 | modèle 4, risque SMSI R04 4 | [À CONFIRMER en atelier] |
| FE4 | BV-MODEL | Intégrité | Modèle empoisonné ou altéré, qui donne de mauvais résultats aux clients | Mauvaises décisions chez les clients, responsabilité engagée, questions au titre de l'AI Act | G3 | modèle 3 | [À CONFIRMER en atelier] |
| FE5 | BV-CODE | Intégrité | Code malveillant glissé dans une version livrée | Clients compromis à travers notre produit | G4 | modèle 4 | [À CONFIRMER en atelier] |
| FE6 | BV-CODE | Confidentialité | Code source volé | Failles trouvées plus vite par les attaquants, savoir-faire copié | G2 | modèle 2 | [À CONFIRMER en atelier] |

### Échelle de gravité

| Niveau | Signification |
|---|---|
| G1 | Mineure : absorbée dans le fonctionnement normal |
| G2 | Significative : visible par certains clients, réglée en quelques jours |
| G3 | Grave : dommage durable pour les clients, les finances ou la conformité |
| G4 | Critique : menace l'agrément, les contrats principaux ou l'entreprise elle-même |

## Socle de sécurité

Référentiels que l'entreprise doit déjà respecter : RGPD, AI Act (RIA), ISO 27001, ISO 42001.

État ISO 27001 d'après le registre (analyse d'écarts et preuves). Note : prouvé 100 %, en place 75 %, rédigé 50 %, en cours 25 %.

| Thème | Applicables | Prouvées | En place ou rédigées | En cours | Non commencées | % |
|---|---|---|---|---|---|---|
| Clauses 4-10 | 25 | 0 | 4 | 4 | 17 | 13 |
| A.5 Organisationnelles | 37 | 0 | 15 | 3 | 19 | 29 |
| A.6 Personnes | 8 | 1 | 3 | 1 | 3 | 41 |
| A.7 Physiques | 7 | 0 | 4 | 1 | 2 | 46 |
| A.8 Technologiques | 33 | 2 | 15 | 7 | 9 | 42 |

### Écarts au socle

| ID | Exigence | Statut |
|---|---|---|
| 4.2 | Savoir qui attend quoi en sécurité (clients, autorités, partenaires) | en cours |
| 4.3 | Définir le périmètre du SMSI | en cours |
| 4.4 | Mettre en place et faire vivre le SMSI | non commencé |
| 6.1.1 | Prévoir les actions face aux risques et opportunités | non commencé |
| 6.1.2 | Une méthode d'appréciation des risques définie | non commencé |
| 6.1.3 | Traitement des risques et déclaration d'applicabilité | non commencé |
| 6.2 | Des objectifs de sécurité mesurables | non commencé |
| 6.3 | Planifier les changements du SMSI | non commencé |
| 7.1 | Des ressources pour la sécurité | non commencé |
| 7.2 | Compétence des personnes qui font la sécurité | en cours |
| 7.3 | Le personnel connaît la politique et son rôle | non commencé |
| 7.4 | Planifier la communication sécurité | non commencé |
| 7.5 | Maîtriser les documents et enregistrements | en cours |
| 8.1 | Planifier et maîtriser les opérations de sécurité | non commencé |
| 8.2 | Réaliser les appréciations des risques prévues | non commencé |
| 8.3 | Mettre en œuvre le plan de traitement des risques | non commencé |
| 9.1 | Surveiller et mesurer la sécurité | non commencé |
| 9.2 | Audit interne | non commencé |
| 9.3 | Revue de direction | non commencé |
| 10.1 | Amélioration continue | non commencé |

…et 46 autres dans le classeur.

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Dirigeant (sécurité par intérim) |
| 1.0 | | Approuvé par la direction | |
