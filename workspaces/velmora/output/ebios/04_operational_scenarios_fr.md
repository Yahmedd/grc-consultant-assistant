# EBIOS RM : Scénarios opérationnels

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| EBIOS-04 | 0.1 | Projet | 2026-12-18 | Responsable sécurité | Direction | Interne | Atelier 4 EBIOS RM, ISO 27001 6.1.2 d, A.5.7 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Comment chaque scénario stratégique se déroulerait techniquement, en quatre phases : se renseigner sur la cible, entrer, trouver ce qui compte, agir. Chaque étape est rattachée aux techniques MITRE ATT&CK (attack.mitre.org), pour que l'équipe sécurité vérifie sa détection face à elles.

Scan de vulnérabilités du 2026-12-18 : 5 faille(s) exploitée(s) en ce moment sont ouvertes sur les hôtes du client. La vraisemblance des scénarios qui démarrent par une faille connue est relevée de deux niveaux, comme dans le registre des risques du SMSI.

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
| OS1 | SS1 Le groupe atteint les données de cartes via un hébergeur ou un accès distant exposé, puis les exfiltre | V2 | V4 | scan du 2026-12-18 : 5 faille(s) exploitée(s) sur les hôtes du client | R03, R06 | [À CONFIRMER en atelier] |
| OS2 | SS2 Le groupe entre par un équipement exposé non corrigé, puis chiffre les systèmes de paiement et leurs sauvegardes | V3 | V4 | scan du 2026-12-18 : 5 faille(s) exploitée(s) sur les hôtes du client | R08, R01, R09 | [À CONFIRMER en atelier] |
| OS3 | SS3 Le réseau recrute ou piège un salarié pour modifier des ordres de paiement et désactiver les règles anti-fraude | V2 | V2 | - | R02, R07 | [À CONFIRMER en atelier] |
| OS4 | SS4 Un salarié exporte les données d'identité des clients et les revend | V2 | V2 | - | R04, R07 | [À CONFIRMER en atelier] |

## OS1 : Le groupe atteint les données de cartes via un hébergeur ou un accès distant exposé, puis les exfiltre

| # | Phase | Action de l'attaquant | ATT&CK |
|---|---|---|---|
| 1 | Connaître | Cartographier salariés, fournisseurs et services exposés à partir de sources publiques | T1593, T1589 |
| 2 | Entrer | Hameçonner un administrateur du fournisseur ou abuser d'un accès distant exposé | T1566, T1199, T1133 |
| 3 | Trouver | Chercher les bases et fichiers qui contiennent des données de cartes | T1083, T1213 |
| 4 | Exploiter | Exfiltrer les données de cartes par petits lots | T1041, T1567 |

## OS2 : Le groupe entre par un équipement exposé non corrigé, puis chiffre les systèmes de paiement et leurs sauvegardes

| # | Phase | Action de l'attaquant | ATT&CK |
|---|---|---|---|
| 1 | Connaître | Scanner Internet pour trouver la passerelle VPN et le wiki public | T1595 |
| 2 | Entrer | Exploiter une faille connue de l'équipement exposé | T1190, T1133 |
| 3 | Trouver | Élever ses privilèges et repérer serveurs et sauvegardes | T1068, T1087 |
| 4 | Exploiter | Supprimer les sauvegardes puis chiffrer les systèmes de paiement | T1490, T1486 |

## OS3 : Le réseau recrute ou piège un salarié pour modifier des ordres de paiement et désactiver les règles anti-fraude

| # | Phase | Action de l'attaquant | ATT&CK |
|---|---|---|---|
| 1 | Connaître | Identifier les salariés des opérations de paiement et leurs habitudes | T1589 |
| 2 | Entrer | Utiliser un complice interne ou un compte hameçonné aux identifiants valides | T1078, T1566 |
| 3 | Trouver | Atteindre le back-office de paiement et le paramétrage anti-fraude | T1213 |
| 4 | Exploiter | Modifier les bénéficiaires et désactiver les règles qui le détecteraient | T1565.001, T1657 |

## OS4 : Un salarié exporte les données d'identité des clients et les revend

| # | Phase | Action de l'attaquant | ATT&CK |
|---|---|---|---|
| 1 | Entrer | Utiliser son propre accès légitime | T1078 |
| 2 | Trouver | Interroger la base clients au-delà du besoin du poste | T1213 |
| 3 | Exploiter | Envoyer l'export vers un stockage cloud personnel | T1567.002 |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
