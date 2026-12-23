# EBIOS RM : Scénarios stratégiques et écosystème

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| EBIOS-03 | 0.1 | Projet | 2026-12-18 | Responsable sécurité | Direction | Interne | Atelier 3 EBIOS RM, ISO 27001 A.5.19-A.5.22, DORA Art. 28 |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

L'attaquant passe rarement par la porte d'entrée : fournisseurs, partenaires et outils sont souvent plus faciles. Chaque partie prenante est notée de 1 à 4 : dépendance de l'entreprise envers elle, pénétration dans les systèmes, maturité de sa sécurité et confiance qu'on peut lui accorder. Niveau de menace = (dépendance × pénétration) ÷ (maturité × confiance). À partir de 2 : zone de danger ; de 1 : zone de contrôle ; sous 1 : veille.

## Cartographie de l'écosystème

| Partie prenante | Catégorie | Dépendance | Pénétration | Maturité | Confiance | Menace | Zone | Statut |
|---|---|---|---|---|---|---|---|---|
| ⚠ **Nimbus Hosting** | Fournisseur | 4 | 3 | 2 | 2 | 3 | Danger : agir maintenant | [À CONFIRMER en atelier] |
| ⚠ **Clarivo HR** | Fournisseur | 4 | 3 | 2 | 2 | 3 | Danger : agir maintenant | [À CONFIRMER en atelier] |
| ⚠ **Commerçants connectés par API** | Client | 3 | 3 | 2 | 2 | 2.25 | Danger : agir maintenant | [À CONFIRMER en atelier] |
| Amazon | Fournisseur cloud ou éditeur | 4 | 3 | 3 | 3 | 1.33 | Contrôle : surveiller | [À CONFIRMER en atelier] |
| OVHcloud | Fournisseur cloud ou éditeur | 4 | 3 | 3 | 3 | 1.33 | Contrôle : surveiller | [À CONFIRMER en atelier] |
| Banque partenaire | Partenaire financier | 4 | 3 | 3 | 3 | 1.33 | Contrôle : surveiller | [À CONFIRMER en atelier] |
| Sendora | Fournisseur | 3 | 2 | 3 | 3 | 0.67 | Veille : acceptable | [À CONFIRMER en atelier] |
| Brightdesk | Fournisseur | 3 | 2 | 3 | 3 | 0.67 | Veille : acceptable | [À CONFIRMER en atelier] |
| Fortinet | Fournisseur cloud ou éditeur | 2 | 3 | 3 | 3 | 0.67 | Veille : acceptable | [À CONFIRMER en atelier] |
| Atlassian | Fournisseur cloud ou éditeur | 2 | 3 | 3 | 3 | 0.67 | Veille : acceptable | [À CONFIRMER en atelier] |
| Réseaux de cartes et acquéreur | Partenaire financier | 4 | 2 | 4 | 3 | 0.67 | Veille : acceptable | [À CONFIRMER en atelier] |
| Microsoft | Fournisseur cloud ou éditeur | 2 | 2 | 3 | 3 | 0.44 | Veille : acceptable | [À CONFIRMER en atelier] |
| Google | Fournisseur cloud ou éditeur | 2 | 2 | 3 | 3 | 0.44 | Veille : acceptable | [À CONFIRMER en atelier] |
| Apple | Fournisseur cloud ou éditeur | 2 | 2 | 3 | 3 | 0.44 | Veille : acceptable | [À CONFIRMER en atelier] |
| VMware | Fournisseur cloud ou éditeur | 2 | 2 | 3 | 3 | 0.44 | Veille : acceptable | [À CONFIRMER en atelier] |
| Pixelcraft Studio | Fournisseur | 1 | 1 | 3 | 3 | 0.11 | Veille : acceptable | [À CONFIRMER en atelier] |

Les plus dangereuses : Nimbus Hosting, Clarivo HR, Commerçants connectés par API.

## Scénarios stratégiques

| ID | Source de risque et objectif | Scénario | En passant par | Événements redoutés | Gravité | Statut |
|---|---|---|---|---|---|---|
| SS1 | SR1 Groupe cybercriminel organisé | Le groupe atteint les données de cartes via un hébergeur ou un accès distant exposé, puis les exfiltre | Nimbus Hosting, Amazon, OVHcloud, attaque directe | FE2 | G4 | [À CONFIRMER en atelier] |
| SS2 | SR2 Groupe cybercriminel organisé | Le groupe entre par un équipement exposé non corrigé, puis chiffre les systèmes de paiement et leurs sauvegardes | Amazon, OVHcloud, attaque directe | FE1 | G4 | [À CONFIRMER en atelier] |
| SS3 | SR3 Réseau de fraude avec un complice interne | Le réseau recrute ou piège un salarié pour modifier des ordres de paiement et désactiver les règles anti-fraude | attaque directe | FE3, FE5 | G4 | [À CONFIRMER en atelier] |
| SS4 | SR4 Salarié malveillant ou corrompu | Un salarié exporte les données d'identité des clients et les revend | attaque directe | FE4 | G4 | [À CONFIRMER en atelier] |

## Mesures de sécurité de l'écosystème

Pour chaque partie prenante en zone de danger, des mesures qui abaissent son niveau de menace (relever maturité ou confiance, ou réduire la pénétration).

| Partie prenante | Mesure | ISO 27001 annexe A |
|---|---|---|
| Nimbus Hosting | Clauses de sécurité, droit d'audit et revue annuelle des fournisseurs clés; Authentification multifacteur sur tout accès distant, administrateur et cloud | A.5.19, A.5.20, A.5.22, A.8.5, A.5.17 |
| Clarivo HR | Clauses de sécurité, droit d'audit et revue annuelle des fournisseurs clés; Authentification multifacteur sur tout accès distant, administrateur et cloud | A.5.19, A.5.20, A.5.22, A.8.5, A.5.17 |
| Commerçants connectés par API | Moindre privilège et revue des accès chaque trimestre; Journaux centralisés des accès aux données et systèmes sensibles, avec alertes | A.5.15, A.5.18, A.8.2, A.8.15, A.8.16 |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2026-12-18 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
