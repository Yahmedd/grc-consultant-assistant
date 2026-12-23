# EBIOS RM : Cadrage et socle de sécurité

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| EBIOS-01 | 0.1 | Projet | 2026-12-18 | Responsable sécurité | Direction | Interne | Atelier 1 EBIOS RM, ISO 27001 4.3, 6.1.2, PCI DSS |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

EBIOS Risk Manager est la méthode d'analyse de risque publiée par l'ANSSI. Elle se déroule en cinq ateliers : ce qu'il faut protéger et son niveau de protection actuel (1), qui attaquerait et pourquoi (2), par quels partenaires et fournisseurs passerait l'attaque (3), comment elle se déroulerait étape par étape (4), et ce que l'on décide pour chaque risque (5). Le résultat tient lieu d'appréciation des risques ISO 27001 (exigences 6.1.2 et 8.2).

Ceci est un projet construit à partir des fichiers du client. Chaque valeur marquée [À CONFIRMER en atelier] est une proposition à discuter avec les personnes concernées ; l'analyse n'est définitive qu'une fois confirmée en atelier et les risques résiduels signés par la direction.

## Missions

- Faire circuler l'argent des clients de façon sûre et dans les délais
- Garder l'agrément de paiement et la confiance de la banque partenaire
- Détecter et arrêter la fraude avant que les clients ne perdent de l'argent

## Valeurs métier et biens supports

Les valeurs métier sont les activités de la BIA et les informations dont vit l'entreprise. Les biens supports viennent de assets.csv.

| ID | Nature | Valeur métier | Responsable | Biens supports | Statut |
|---|---|---|---|---|---|
| BV-PAY | Processus | Traitement des paiements | Responsable des paiements | AS-01 Données clients; AS-03 Données de cartes; AS-04 Hébergement : AWS (région Paris); AS-05 Hébergement : OVHcloud; AS-12 Salariés et savoir-faire; AS-09 Nimbus Hosting | confirmé |
| BV-FRD | Processus | Surveillance de la fraude | Responsable des risques | AS-01 Données clients; AS-04 Hébergement : AWS (région Paris); AS-05 Hébergement : OVHcloud; AS-08 Outils d'IA utilisés | confirmé |
| BV-SET | Processus | Règlement et rapprochement | Directeur financier | AS-01 Données clients; AS-04 Hébergement : AWS (région Paris); AS-05 Hébergement : OVHcloud | confirmé |
| BV-SUP | Processus | Support client | Responsable du service client | AS-06 Messagerie et outils collaboratifs; AS-07 Ordinateurs portables et téléphones; AS-12 Salariés et savoir-faire; AS-11 Sendora | confirmé |
| BV-REG | Processus | Déclarations réglementaires | Responsable de la conformité | AS-01 Données clients; AS-06 Messagerie et outils collaboratifs; AS-12 Salariés et savoir-faire | confirmé |
| BV-KYC | Processus | Entrée en relation (KYC) | Responsable de la conformité | AS-01 Données clients; AS-04 Hébergement : AWS (région Paris); AS-05 Hébergement : OVHcloud | [À CONFIRMER en atelier] |
| BV-HR | Processus | Paie et RH | Responsable RH | AS-02 Données salariés et RH; AS-12 Salariés et savoir-faire; AS-10 Clarivo HR | [À CONFIRMER en atelier] |
| BV-CARD | Information | Données de cartes et de paiement | Responsable sécurité | AS-03 Données de cartes; AS-01 Données clients; AS-04 Hébergement : AWS (région Paris); AS-05 Hébergement : OVHcloud | [À CONFIRMER en atelier] |
| BV-CUST | Information | Données d'identité des clients (KYC) | Responsable sécurité | AS-01 Données clients; AS-04 Hébergement : AWS (région Paris); AS-05 Hébergement : OVHcloud | [À CONFIRMER en atelier] |
| BV-RULES | Information | Règles et scores de détection de la fraude | Responsable sécurité | AS-08 Outils d'IA utilisés; AS-04 Hébergement : AWS (région Paris); AS-05 Hébergement : OVHcloud | [À CONFIRMER en atelier] |

## Événements redoutés

La gravité part du modèle sectoriel, puis prend la plus haute valeur entre l'impact BIA de l'activité et l'impact du risque correspondant dans le registre du SMSI.

| ID | Valeur métier | Critère | Événement redouté | Impacts | Gravité | Fondée sur | Statut |
|---|---|---|---|---|---|---|---|
| FE1 | BV-PAY | Disponibilité | Traitement des paiements arrêté au-delà de l'arrêt supportable | Paiements bloqués, pénalités de la banque partenaire, questions de l'autorité de contrôle | G4 | modèle 4, BIA PAY 4, risque SMSI R01 4 | [À CONFIRMER en atelier] |
| FE2 | BV-CARD | Confidentialité | Données de cartes volées et revendues | Coûts de réémission des cartes, amendes des réseaux, perte de la conformité PCI | G4 | modèle 4, risque SMSI R03 4 | [À CONFIRMER en atelier] |
| FE3 | BV-PAY | Intégrité | Ordres de paiement modifiés ou créés pour détourner de l'argent | Perte financière directe, plaintes clients, déclaration à l'autorité de contrôle | G4 | modèle 4, BIA PAY 4, risque SMSI R07 4 | [À CONFIRMER en atelier] |
| FE4 | BV-CUST | Confidentialité | Fuite des données d'identité des clients | Notification RGPD, usurpation d'identité des clients, perte de confiance | G4 | modèle 3, risque SMSI R04 4 | [À CONFIRMER en atelier] |
| FE5 | BV-RULES | Intégrité | Règles anti-fraude désactivées ou altérées | La fraude passe sans être vue pendant plusieurs jours | G4 | modèle 3, risque SMSI R07 4 | [À CONFIRMER en atelier] |
| FE6 | BV-REG | Intégrité | Déclaration réglementaire déposée en retard ou erronée | Mise en demeure ou sanction de l'autorité de contrôle | G4 | modèle 2, BIA REG 4, risque SMSI R10 4 | [À CONFIRMER en atelier] |

### Échelle de gravité

| Niveau | Signification |
|---|---|
| G1 | Mineure : absorbée dans le fonctionnement normal |
| G2 | Significative : visible par certains clients, réglée en quelques jours |
| G3 | Grave : dommage durable pour les clients, les finances ou la conformité |
| G4 | Critique : menace l'agrément, les contrats principaux ou l'entreprise elle-même |

## Socle de sécurité

Référentiels que l'entreprise doit déjà respecter : RGPD, DORA, PCI DSS v4.0.1, AI Act (RIA), ISO 27001, SOC 2.

État ISO 27001 d'après le registre (analyse d'écarts et preuves). Note : prouvé 100 %, en place 75 %, rédigé 50 %, en cours 25 %.

| Thème | Applicables | Prouvées | En place ou rédigées | En cours | Non commencées | % |
|---|---|---|---|---|---|---|
| A.5 Organisationnelles | 32 | 29 | 0 | 3 | 0 | 93 |
| A.6 Personnes | 6 | 5 | 0 | 1 | 0 | 88 |
| A.7 Physiques | 8 | 8 | 0 | 0 | 0 | 100 |
| A.8 Technologiques | 27 | 24 | 0 | 2 | 1 | 91 |

### Écarts au socle

| ID | Exigence | Statut |
|---|---|---|
| A.5.23 | Sécurité des services cloud utilisés | en cours |
| A.5.28 | Conserver les preuves après un incident | en cours |
| A.5.30 | Informatique prête à assurer la continuité après une perturbation | en cours |
| A.6.3 | Sensibilisation et formation du personnel | en cours |
| A.8.14 | Systèmes redondants pour éviter un point de défaillance unique | en cours |
| A.8.28 | Écrire du code sécurisé | non commencé |
| A.8.11 | Masquer ou anonymiser les données sensibles | en cours |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
