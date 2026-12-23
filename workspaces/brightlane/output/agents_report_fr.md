# Brightlane AI (fictif) : Registre des agents IA et contrôles de risque

Date du rapport : 2027-01-15. Fondé sur ce que le client a déclaré et exporté ; un agent que personne n'a déclaré et qui n'a laissé aucun fichier ici n'est pas dans ce rapport.

**8 agents, 17 constats** (9 élevés, 8 moyens, 0 faibles). 1 agent(s) sans constat ni réponse manquante.

## Constats

| Gravité | Agent | Constat | À faire | OWASP | ISO 42001 | ISO 27001 |
|---|---|---|---|---|---|---|
| **élevée** | AG-1 Support reply agent | Lit du contenu extérieur, voit des données privées et peut les envoyer : des instructions cachées dans un document ou un email pourraient faire fuir des données | Supprimer l'un des trois (contenu extérieur, données privées, envoi), ou faire vérifier par une personne avant tout envoi | ASI01 | A.9.4 | A.8.12 |
| **élevée** | AG-3 CRM clean-up | Droits sans raison écrite : suppression | Réduire à la lecture seule, ou faire écrire la raison par le responsable | ASI02 | A.9.4 | A.8.2 |
| **élevée** | AG-3 CRM clean-up | Son créateur a quitté l'entreprise | Vérifier sous quel compte il tourne et le confier à un responsable présent | ASI03 | A.3.2 | A.5.16 |
| **élevée** | AG-4 Invoice helper | Secret possible dans invoice_helper.md, ligne 2 | Révoquer le secret, en créer un nouveau et le garder dans un coffre | ASI03 | A.6.2.3 | A.5.17 |
| **élevée** | AG-5 Coding agent | Secret possible dans coding_agent_mcp.json, champ « internal-docs.headers.Authorization » | Révoquer le secret, en créer un nouveau et le garder dans un coffre | ASI03 | A.6.2.3 | A.5.17 |
| **élevée** | AG-5 Coding agent | La connexion « internal-docs » n'est pas chiffrée (http) | Passer en HTTPS ou couper la connexion | ASI07 | A.10.3 | A.8.24 |
| **élevée** | AG-7 Browser assistant | Lit du contenu extérieur, voit des données privées et peut les envoyer : des instructions cachées dans un document ou un email pourraient faire fuir des données | Supprimer l'un des trois (contenu extérieur, données privées, envoi), ou faire vérifier par une personne avant tout envoi | ASI01 | A.9.4 | A.8.12 |
| **élevée** | AG-7 Browser assistant | Droits sans raison écrite : exécution | Réduire à la lecture seule, ou faire écrire la raison par le responsable | ASI02 | A.9.4 | A.8.2 |
| **élevée** | AG-7 Browser assistant | Interdit, mais utilisé il y a 4 jours | L'arrêter et retirer ses accès | ASI10 | A.9.2 | A.5.10 |
| **moyenne** | AG-3 CRM clean-up | Utilisé sans décision (en revue) | Décider : approuver, autoriser ou refuser | ASI10 | A.9.2 | A.5.10 |
| **moyenne** | AG-4 Invoice helper | Numéro de compte bancaire dans invoice_helper.md, ligne 3 | Confirmer s'il s'agit de données personnelles et les retirer du fichier | LLM02 | A.4.3 | A.5.34 |
| **moyenne** | AG-5 Coding agent | La connexion « database » installe « @fictional/database-mcp » sans version fixée | Fixer la version exacte après avoir vérifié l'éditeur | ASI04 | A.10.3 | A.5.21 |
| **moyenne** | AG-5 Coding agent | La connexion « database » est dans coding_agent_mcp.json mais pas dans le registre | Trouver qui l'utilise et l'ajouter au registre | ASI10 | A.4.4 | A.5.9 |
| **moyenne** | AG-6 Meeting summariser | Toute l'entreprise peut l'utiliser et il peut modifier ou envoyer des données | Limiter l'accès aux personnes qui en ont besoin | ASI03 | A.9.2 | A.5.15 |
| **moyenne** | AG-6 Meeting summariser | Inutilisé depuis 148 jours mais garde ses accès | Retirer ses accès, ou faire confirmer son utilité par le responsable | ASI03 | A.6.2.6 | A.5.18 |
| **moyenne** | - (absent du registre) | marketing_mcp.json ne correspond à aucun agent du registre | Trouver qui l'utilise et l'ajouter au registre | ASI10 | A.4.4 | A.5.9 |
| **moyenne** | - (absent du registre) | Connexion « newsletter » : aucune authentification visible dans la configuration | Confirmer comment le serveur authentifie ; l'exiger si ce n'est pas le cas | ASI07 | A.10.3 | A.8.5 |

## Registre

| ID | Agent | Responsable | Qui peut l'utiliser | Accès | Statut | Constats | Réponses manquantes |
|---|---|---|---|---|---|---|---|
| AG-1 | Support reply agent | Head of support | équipe | tickets : lecture, crm : lecture, mail : envoi | approuvé | 1 | - |
| AG-2 | Release notes writer | CTO | équipe | code : lecture | approuvé | 0 | - |
| AG-3 | CRM clean-up | - | une personne | crm : lecture, crm : suppression | en revue | 3 | 1 |
| AG-4 | Invoice helper | Finance officer | entreprise | invoices : lecture | autorisé | 2 | - |
| AG-5 | Coding agent | CTO | équipe | code : lecture, code : écriture, terminal : exécution | approuvé | 4 | - |
| AG-6 | Meeting summariser | Office manager | entreprise | calendar : lecture, notes : envoi | autorisé | 2 | - |
| AG-7 | Browser assistant | Sales manager | une personne | browser : exécution | interdit | 3 | - |
| AG-8 | Candidate mailer | HR lead | ? | ? | en revue | 0 | 4 |

Références OWASP : Top 10 for Agentic Applications 2026 (ASI) et Top 10 for LLM Applications 2025 (LLM). Le lien avec les mesures ISO est ma propre lecture.
