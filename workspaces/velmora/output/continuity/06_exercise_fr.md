# Exercice de continuité

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| BCM-06 | 0.1 | Projet | 2027-01-15 | Responsable sécurité | Direction | Interne | ISO 22301 8.5, ISO 27001 A.5.30, DORA Art. 11(6) |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

**Scénario : Rançongiciel via une faille non corrigée (Windows CLFS driver privilege escalation)**

Choisi parce que le dernier scan de vulnérabilités a trouvé 5 faille(s) exploitée(s) en ce moment sur vos systèmes.

Format : exercice sur table de deux heures. Rien n'est coupé. Un animateur lit chaque événement ; l'équipe dit ce qu'elle fait et on confronte au plan.

Aucun exercice enregistré : l'ISO 27001 (A.5.30) et DORA attendent que les plans soient testés.

## Déroulé

| Temps | Ce qui se passe | Question à l'équipe | Attendu selon le plan |
|---|---|---|---|
| T+0 | Traitement des paiements s'arrête. Alertes de supervision, les clients commencent à appeler. | Qui est prévenu en premier ? Qui réunit la cellule de crise ? | Cellule de crise réunie sous 30 min (BCM-05) |
| T+30 min | L'informatique trouve des fichiers chiffrés et une demande de rançon. | Déclencher le plan de continuité ? Isoler quoi ? | Plan déclenché, décision notée avec l'heure |
| T+1 h | Un journaliste et un client clé demandent ce qui se passe. | Que dit-on, qui le dit ? | Un message validé, envoyé par le responsable communication |
| T+1 h 30 | Faut-il déclarer l'incident ? Des données personnelles sont peut-être touchées. | Quelles autorités, dans quels délais ? | Délais lancés, premières déclarations préparées (mode incident du tableau de bord) |
| T+2 h | L'objectif de reprise de Traitement des paiements est atteint. | L'activité est-elle revenue, en mode normal ou dégradé ? Les données restaurées sont-elles saines ? | Reprise sous 2 h, ou mode dégradé en place |

## Grille d'évaluation

| Point | Cible | Constaté | OK |
|---|---|---|---|
| Cellule de crise réunie | 30 min |  |  |
| Déclenchement décidé et noté | 1 h |  |  |
| Premier message au personnel et aux clients | 1 h |  |  |
| Délais de déclaration identifiés | 2 h |  |  |
| Traitement des paiements revenue ou en mode dégradé | 2 h |  |  |
| Surveillance de la fraude revenue ou en mode dégradé | 2 h |  |  |
| Contacts de BCM-05 joignables | 100 % |  |  |

## Après l'exercice

- Chaque écart devient une action corrective (ISMS-09) avec un responsable et une date
- Enregistrer l'exercice dans isms_records.csv (type exercise) : le contrôle de préparation à l'audit le recherche

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
