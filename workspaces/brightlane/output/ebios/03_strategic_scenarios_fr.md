# EBIOS RM : Scénarios stratégiques et écosystème

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| EBIOS-03 | 0.1 | Projet | 2026-12-18 | Dirigeant (sécurité par intérim) | Direction | Interne | Atelier 3 EBIOS RM, ISO 27001 A.5.19-A.5.22 |

**Brightlane AI** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

L'attaquant passe rarement par la porte d'entrée : fournisseurs, partenaires et outils sont souvent plus faciles. Chaque partie prenante est notée de 1 à 4 : dépendance de l'entreprise envers elle, pénétration dans les systèmes, maturité de sa sécurité et confiance qu'on peut lui accorder. Niveau de menace = (dépendance × pénétration) ÷ (maturité × confiance). À partir de 2 : zone de danger ; de 1 : zone de contrôle ; sous 1 : veille.

## Cartographie de l'écosystème

| Partie prenante | Catégorie | Dépendance | Pénétration | Maturité | Confiance | Menace | Zone | Statut |
|---|---|---|---|---|---|---|---|---|
| ⚠ **Plateformes ouvertes de modèles et de jeux de données** | Source open source | 3 | 2 | 1 | 2 | 3 | Danger : agir maintenant | [À CONFIRMER en atelier] |
| Clients grands comptes avec accès API | Client | 2 | 3 | 2 | 2 | 1.5 | Contrôle : surveiller | [À CONFIRMER en atelier] |
| Prestataires d'annotation de données | Fournisseur | 2 | 3 | 2 | 2 | 1.5 | Contrôle : surveiller | [À CONFIRMER en atelier] |
| Google | Fournisseur cloud ou éditeur | 4 | 3 | 3 | 3 | 1.33 | Contrôle : surveiller | [À CONFIRMER en atelier] |
| Linux | Fournisseur cloud ou éditeur | 2 | 3 | 3 | 3 | 0.67 | Veille : acceptable | [À CONFIRMER en atelier] |
| GitLab | Fournisseur cloud ou éditeur | 2 | 3 | 3 | 3 | 0.67 | Veille : acceptable | [À CONFIRMER en atelier] |
| Cloudflare | Fournisseur cloud ou éditeur | 2 | 3 | 3 | 3 | 0.67 | Veille : acceptable | [À CONFIRMER en atelier] |
| Apple | Fournisseur cloud ou éditeur | 2 | 2 | 3 | 3 | 0.44 | Veille : acceptable | [À CONFIRMER en atelier] |
| Python | Fournisseur cloud ou éditeur | 2 | 2 | 3 | 3 | 0.44 | Veille : acceptable | [À CONFIRMER en atelier] |

Les plus dangereuses : Plateformes ouvertes de modèles et de jeux de données.

## Scénarios stratégiques

| ID | Source de risque et objectif | Scénario | En passant par | Événements redoutés | Gravité | Statut |
|---|---|---|---|---|---|---|
| SS1 | SR1 Concurrent ou espion industriel | Le concurrent vole les poids des modèles via un compte cloud ou de dépôt de code dérobé | Google, attaque directe | FE2, FE6 | G4 | [À CONFIRMER en atelier] |
| SS2 | SR2 Groupe cybercriminel organisé | Le groupe exploite une faille d'un service exposé, copie des données puis menace de les publier | Google, attaque directe | FE3, FE1 | G4 | [À CONFIRMER en atelier] |
| SS3 | SR3 Attaquant de la chaîne d'approvisionnement | L'attaquant introduit du code malveillant par la chaîne d'intégration ou un modèle open source piégé, qui arrive chez les clients | Plateformes ouvertes de modèles et de jeux de données, Google | FE5, FE4 | G4 | [À CONFIRMER en atelier] |
| SS4 | SR4 Salarié sur le départ | Un salarié sur le départ copie modèles et code vers un compte personnel | attaque directe | FE2, FE6 | G4 | [À CONFIRMER en atelier] |

## Mesures de sécurité de l'écosystème

Pour chaque partie prenante en zone de danger, des mesures qui abaissent son niveau de menace (relever maturité ou confiance, ou réduire la pénétration).

| Partie prenante | Mesure | ISO 27001 annexe A |
|---|---|---|
| Plateformes ouvertes de modèles et de jeux de données | Versions signées ; dépendances et modèles externes vérifiés avant livraison ; branches protégées | A.8.28, A.8.32, A.5.21 |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Dirigeant (sécurité par intérim) |
| 1.0 | | Approuvé par la direction | |
