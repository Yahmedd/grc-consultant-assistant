# Questions aux responsables d'agents (brouillons, rien n'a été envoyé)

## CTO

Bonjour, nous recensons les agents IA utilisés dans l'entreprise. Pouvez-vous répondre pour ceux-ci ?

### AG-2 Release notes writer

- Accès : code : lecture
- Est-il toujours utile, et pour quoi ?
- Chaque accès listé est-il nécessaire ? Si oui, pourquoi ?

### AG-5 Coding agent

- Accès : code : lecture, code : écriture, terminal : exécution
- Est-il toujours utile, et pour quoi ?
- Chaque accès listé est-il nécessaire ? Si oui, pourquoi ?
- À corriger : Secret possible dans coding_agent_mcp.json, champ « internal-docs.headers.Authorization ». Révoquer le secret, en créer un nouveau et le garder dans un coffre.
- À corriger : La connexion « internal-docs » n'est pas chiffrée (http). Passer en HTTPS ou couper la connexion.
- À corriger : La connexion « database » installe « @fictional/database-mcp » sans version fixée. Fixer la version exacte après avoir vérifié l'éditeur.
- À corriger : La connexion « database » est dans coding_agent_mcp.json mais pas dans le registre. Trouver qui l'utilise et l'ajouter au registre.

## Finance officer

Bonjour, nous recensons les agents IA utilisés dans l'entreprise. Pouvez-vous répondre pour ceux-ci ?

### AG-4 Invoice helper

- Accès : invoices : lecture
- Est-il toujours utile, et pour quoi ?
- Chaque accès listé est-il nécessaire ? Si oui, pourquoi ?
- À corriger : Secret possible dans invoice_helper.md, ligne 2. Révoquer le secret, en créer un nouveau et le garder dans un coffre.
- À corriger : Numéro de compte bancaire dans invoice_helper.md, ligne 3. Confirmer s'il s'agit de données personnelles et les retirer du fichier.

## HR lead

Bonjour, nous recensons les agents IA utilisés dans l'entreprise. Pouvez-vous répondre pour ceux-ci ?

### AG-8 Candidate mailer

- Accès : ?
- Est-il toujours utile, et pour quoi ?
- Chaque accès listé est-il nécessaire ? Si oui, pourquoi ?
- Merci de préciser aussi : qui peut l'utiliser; à quoi il a accès; lit-il du contenu extérieur (emails, web, fichiers clients); sa dernière utilisation.

## Head of support

Bonjour, nous recensons les agents IA utilisés dans l'entreprise. Pouvez-vous répondre pour ceux-ci ?

### AG-1 Support reply agent

- Accès : tickets : lecture, crm : lecture, mail : envoi
- Est-il toujours utile, et pour quoi ?
- Chaque accès listé est-il nécessaire ? Si oui, pourquoi ?
- À corriger : Lit du contenu extérieur, voit des données privées et peut les envoyer : des instructions cachées dans un document ou un email pourraient faire fuir des données. Supprimer l'un des trois (contenu extérieur, données privées, envoi), ou faire vérifier par une personne avant tout envoi.

## Office manager

Bonjour, nous recensons les agents IA utilisés dans l'entreprise. Pouvez-vous répondre pour ceux-ci ?

### AG-6 Meeting summariser

- Accès : calendar : lecture, notes : envoi
- Est-il toujours utile, et pour quoi ?
- Chaque accès listé est-il nécessaire ? Si oui, pourquoi ?
- À corriger : Toute l'entreprise peut l'utiliser et il peut modifier ou envoyer des données. Limiter l'accès aux personnes qui en ont besoin.
- À corriger : Inutilisé depuis 148 jours mais garde ses accès. Retirer ses accès, ou faire confirmer son utilité par le responsable.

## Sales manager

Bonjour, nous recensons les agents IA utilisés dans l'entreprise. Pouvez-vous répondre pour ceux-ci ?

### AG-7 Browser assistant

- Accès : browser : exécution
- Est-il toujours utile, et pour quoi ?
- Chaque accès listé est-il nécessaire ? Si oui, pourquoi ?
- À corriger : Lit du contenu extérieur, voit des données privées et peut les envoyer : des instructions cachées dans un document ou un email pourraient faire fuir des données. Supprimer l'un des trois (contenu extérieur, données privées, envoi), ou faire vérifier par une personne avant tout envoi.
- À corriger : Droits sans raison écrite : exécution. Réduire à la lecture seule, ou faire écrire la raison par le responsable.
- À corriger : Interdit, mais utilisé il y a 4 jours. L'arrêter et retirer ses accès.

## Pas encore de responsable : à demander à la direction

Bonjour, nous recensons les agents IA utilisés dans l'entreprise. Pouvez-vous répondre pour ceux-ci ?

### AG-3 CRM clean-up

- Accès : crm : lecture, crm : suppression
- Est-il toujours utile, et pour quoi ?
- Chaque accès listé est-il nécessaire ? Si oui, pourquoi ?
- Merci de préciser aussi : qui en est responsable.
- À corriger : Droits sans raison écrite : suppression. Réduire à la lecture seule, ou faire écrire la raison par le responsable.
- À corriger : Son créateur a quitté l'entreprise. Vérifier sous quel compte il tourne et le confier à un responsable présent.
- À corriger : Utilisé sans décision (en revue). Décider : approuver, autoriser ou refuser.
