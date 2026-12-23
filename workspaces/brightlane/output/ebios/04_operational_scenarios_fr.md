# EBIOS RM : Scénarios opérationnels

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| EBIOS-04 | 0.1 | Projet | 2026-12-18 | Dirigeant (sécurité par intérim) | Direction | Interne | Atelier 4 EBIOS RM, ISO 27001 6.1.2 d, A.5.7 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Comment chaque scénario stratégique se déroulerait techniquement, en quatre phases : se renseigner sur la cible, entrer, trouver ce qui compte, agir. Chaque étape est rattachée aux techniques MITRE ATT&CK (attack.mitre.org), pour que l'équipe sécurité vérifie sa détection face à elles.

Scan de vulnérabilités du 2026-12-18 : 2 faille(s) exploitée(s) en ce moment sont ouvertes sur les hôtes du client. La vraisemblance des scénarios qui démarrent par une faille connue est relevée de deux niveaux, comme dans le registre des risques du SMSI.

## Échelle de vraisemblance

| Niveau | Signification |
|---|---|
| V1 | Peu vraisemblable : demande des moyens rares et de la chance |
| V2 | Plausible : à la portée d'un attaquant motivé |
| V3 | Très vraisemblable : observé souvent contre des entreprises comparables |
| V4 | Quasi certain : le chemin est ouvert aujourd'hui |

## Synthèse

| ID | Scénario stratégique | Modèle | Vraisemblance | Relevée car | Risques SMSI | Statut |
|---|---|---|---|---|---|---|
| OS1 | SS1 Le concurrent vole les poids des modèles via un compte cloud ou de dépôt de code dérobé | V2 | V2 | - | R02, R05 | [À CONFIRMER en atelier] |
| OS2 | SS2 Le groupe exploite une faille d'un service exposé, copie des données puis menace de les publier | V3 | V4 | scan du 2026-12-18 : 2 faille(s) exploitée(s) sur les hôtes du client | R08, R01, R04 | [À CONFIRMER en atelier] |
| OS3 | SS3 L'attaquant introduit du code malveillant par la chaîne d'intégration ou un modèle open source piégé, qui arrive chez les clients | V2 | V2 | - | R12, R06 | [À CONFIRMER en atelier] |
| OS4 | SS4 Un salarié sur le départ copie modèles et code vers un compte personnel | V3 | V3 | - | R07 | [À CONFIRMER en atelier] |

## OS1 : Le concurrent vole les poids des modèles via un compte cloud ou de dépôt de code dérobé

| # | Phase | Action de l'attaquant | ATT&CK |
|---|---|---|---|
| 1 | Connaître | Repérer les ingénieurs et leurs outils via leurs profils publics | T1593, T1589 |
| 2 | Entrer | Hameçonner un accès cloud ou trouver un secret laissé dans le code | T1566, T1552.001 |
| 3 | Trouver | Lister les espaces de stockage et les dépôts de code | T1530, T1213.003 |
| 4 | Exploiter | Copier les poids des modèles vers un compte cloud extérieur | T1537 |

## OS2 : Le groupe exploite une faille d'un service exposé, copie des données puis menace de les publier

| # | Phase | Action de l'attaquant | ATT&CK |
|---|---|---|---|
| 1 | Connaître | Scanner les services exposés comme la plateforme de code | T1595 |
| 2 | Entrer | Exploiter une faille connue de ce service | T1190 |
| 3 | Trouver | Élever ses privilèges et atteindre les stockages de données | T1068, T1530 |
| 4 | Exploiter | Exfiltrer les données, puis chiffrer et réclamer une rançon | T1567, T1486 |

## OS3 : L'attaquant introduit du code malveillant par la chaîne d'intégration ou un modèle open source piégé, qui arrive chez les clients

| # | Phase | Action de l'attaquant | ATT&CK |
|---|---|---|---|
| 1 | Connaître | Étudier les dépendances publiques et les modèles que l'entreprise réutilise | T1593 |
| 2 | Entrer | Publier un paquet ou un modèle piégé que la chaîne d'intégration récupère | T1195.001, T1195.002 |
| 3 | Trouver | S'exécuter dans la chaîne d'intégration | T1059 |
| 4 | Exploiter | Livrer aux clients la version ou le modèle altéré | T1195.002, T1565 |

## OS4 : Un salarié sur le départ copie modèles et code vers un compte personnel

| # | Phase | Action de l'attaquant | ATT&CK |
|---|---|---|---|
| 1 | Entrer | Utiliser son propre accès légitime | T1078 |
| 2 | Trouver | Récupérer les dépôts et le stockage des modèles | T1213.003, T1530 |
| 3 | Exploiter | Les envoyer vers un stockage cloud personnel | T1567.002 |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Dirigeant (sécurité par intérim) |
| 1.0 | | Approuvé par la direction | |
