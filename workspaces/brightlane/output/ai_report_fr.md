# Brightlane AI (fictif) : Analyse AI Act et écarts ISO/IEC 42001

Date du rapport : 2027-01-15. Premier filtrage à confirmer avec un conseil juridique ; ce n'est pas un avis juridique.

## Systèmes d'IA et catégorie AI Act

| ID | Système | Rôle | Catégorie | Pourquoi | Échéance principale |
|---|---|---|---|---|---|
| AI-1 | Defect detection | fournisseur | **Risque minimal** | Aucun critère de haut risque ni de transparence | 2025-02-02 |
| AI-2 | Support chatbot | fournisseur et déployeur | **Obligations de transparence** | Échange avec des personnes ou génère du contenu | 2026-08-02 |
| AI-3 | CV screening | déployeur | **Haut risque** | Annexe III domaine 4 : emploi et gestion des travailleurs | 2027-12-02 |
| AI-4 | X-ray triage | fournisseur | **Haut risque** | Composant de sécurité d'un produit réglementé (medical devices (MDR)) | 2028-08-02 |
| AI-5 | HR ticket sorter | fournisseur | **Risque minimal** | Annexe III domaine 4 (emploi et gestion des travailleurs) mais exception invoquée : narrow procedural task | 2027-12-02 |
| AI-6 | Performance insights | fournisseur | **Haut risque** | Annexe III domaine 4 : emploi et gestion des travailleurs; profilage de personnes, l'exception ne peut donc pas s'appliquer | 2027-12-02 |
| AI-7 | Mood monitor pilot | déployeur | **Interdit** | Pratique interdite : emotion recognition at work | 2025-02-02 |

## Obligations par système

### AI-1 Defect detection (Risque minimal)

| AI Act | Obligation | Applicable depuis / à partir du | Travail ISO 42001 qui le prouve |
|---|---|---|---|
| Art. 4 | Assurer une culture IA suffisante aux personnes qui développent ou utilisent l'IA | 2025-02-02 | 7.2 (en cours), 7.3 (non commencé), A.4.6 (en cours) |

### AI-2 Support chatbot (Obligations de transparence)

| AI Act | Obligation | Applicable depuis / à partir du | Travail ISO 42001 qui le prouve |
|---|---|---|---|
| Art. 4 | Assurer une culture IA suffisante aux personnes qui développent ou utilisent l'IA | 2025-02-02 | 7.2 (en cours), 7.3 (non commencé), A.4.6 (en cours) |
| Art. 50(1) | Informer les personnes qu'elles échangent avec une IA | 2026-08-02 | 7.4 (en cours), A.8.5 (en cours) |
| Art. 50(2) | Marquer le contenu généré comme produit par une IA, de façon lisible par machine | 2026-08-02 | 7.4 (en cours), A.8.5 (en cours) |

### AI-3 CV screening (Haut risque)

| AI Act | Obligation | Applicable depuis / à partir du | Travail ISO 42001 qui le prouve |
|---|---|---|---|
| Art. 4 | Assurer une culture IA suffisante aux personnes qui développent ou utilisent l'IA | 2025-02-02 | 7.2 (en cours), 7.3 (non commencé), A.4.6 (en cours) |
| Art. 26 | Utiliser selon la notice, confier le contrôle humain à des personnes formées, vérifier les données d'entrée, garder les journaux au moins 6 mois, informer les travailleurs concernés | 2027-12-02 | 5.3 (en cours), A.3.2 (non commencé), A.9.2 (documenté), A.9.3 (non commencé) |
| Art. 27 | Analyse d'impact sur les droits fondamentaux si vous êtes un organisme public ou un service public, ou pour le scoring de crédit ou la tarification d'assurance vie/santé | 2027-12-02 | 6.1.4 (non commencé), 8.4 (non commencé), A.5.2 (en cours), A.5.3 (en cours) |

### AI-4 X-ray triage (Haut risque)

| AI Act | Obligation | Applicable depuis / à partir du | Travail ISO 42001 qui le prouve |
|---|---|---|---|
| Art. 4 | Assurer une culture IA suffisante aux personnes qui développent ou utilisent l'IA | 2025-02-02 | 7.2 (en cours), 7.3 (non commencé), A.4.6 (en cours) |
| Art. 9 | Système de gestion des risques sur tout le cycle de vie | 2028-08-02 | 6.1.1 (documenté), 6.1.2 (non commencé), 6.1.3 (documenté), 8.2 (en cours) |
| Art. 10 | Gouvernance des données : qualité, pertinence et biais des données d'entraînement | 2028-08-02 | A.4.3 (non commencé), A.7.2 (non commencé), A.7.3 (en cours), A.7.4 (documenté) |
| Art. 11 | Documentation technique avant la mise sur le marché | 2028-08-02 | 7.5 (documenté), A.4.2 (non commencé), A.4.4 (documenté), A.4.5 (documenté) |
| Art. 12 | Journaux d'événements automatiques | 2028-08-02 | A.6.2.8 (mis en œuvre) |
| Art. 13 | Notice d'utilisation claire pour les utilisateurs | 2028-08-02 | A.8.2 (non commencé), A.9.4 (non commencé), A.10.4 (documenté) |
| Art. 14 | Contrôle humain intégré | 2028-08-02 | - |
| Art. 15 | Exactitude, robustesse et cybersécurité | 2028-08-02 | A.6.2.2 (non commencé), A.6.2.4 (non commencé) |
| Art. 17 | Système de management de la qualité | 2028-08-02 | 4.4 (non commencé), 5.2 (documenté), 8.1 (documenté), A.2.2 (non commencé) |
| Art. 43 | Évaluation de la conformité, marquage CE et déclaration UE de conformité | 2028-08-02 | - |
| Art. 49 | Enregistrement dans la base de données de l'UE | 2028-08-02 | - |
| Art. 72 | Surveillance après commercialisation | 2028-08-02 | 9.1 (non commencé), A.6.2.6 (non commencé) |
| Art. 73 | Signalement des incidents graves à l'autorité | 2028-08-02 | 10.2 (non commencé), A.3.3 (non commencé), A.8.3 (documenté), A.8.4 (documenté) |

### AI-5 HR ticket sorter (Risque minimal)

| AI Act | Obligation | Applicable depuis / à partir du | Travail ISO 42001 qui le prouve |
|---|---|---|---|
| Art. 4 | Assurer une culture IA suffisante aux personnes qui développent ou utilisent l'IA | 2025-02-02 | 7.2 (en cours), 7.3 (non commencé), A.4.6 (en cours) |
| Art. 6(4) | Documenter pourquoi le système n'est pas à haut risque avant la mise sur le marché, et l'enregistrer | 2027-12-02 | 4.1 (non commencé) |

### AI-6 Performance insights (Haut risque)

| AI Act | Obligation | Applicable depuis / à partir du | Travail ISO 42001 qui le prouve |
|---|---|---|---|
| Art. 4 | Assurer une culture IA suffisante aux personnes qui développent ou utilisent l'IA | 2025-02-02 | 7.2 (en cours), 7.3 (non commencé), A.4.6 (en cours) |
| Art. 9 | Système de gestion des risques sur tout le cycle de vie | 2027-12-02 | 6.1.1 (documenté), 6.1.2 (non commencé), 6.1.3 (documenté), 8.2 (en cours) |
| Art. 10 | Gouvernance des données : qualité, pertinence et biais des données d'entraînement | 2027-12-02 | A.4.3 (non commencé), A.7.2 (non commencé), A.7.3 (en cours), A.7.4 (documenté) |
| Art. 11 | Documentation technique avant la mise sur le marché | 2027-12-02 | 7.5 (documenté), A.4.2 (non commencé), A.4.4 (documenté), A.4.5 (documenté) |
| Art. 12 | Journaux d'événements automatiques | 2027-12-02 | A.6.2.8 (mis en œuvre) |
| Art. 13 | Notice d'utilisation claire pour les utilisateurs | 2027-12-02 | A.8.2 (non commencé), A.9.4 (non commencé), A.10.4 (documenté) |
| Art. 14 | Contrôle humain intégré | 2027-12-02 | - |
| Art. 15 | Exactitude, robustesse et cybersécurité | 2027-12-02 | A.6.2.2 (non commencé), A.6.2.4 (non commencé) |
| Art. 17 | Système de management de la qualité | 2027-12-02 | 4.4 (non commencé), 5.2 (documenté), 8.1 (documenté), A.2.2 (non commencé) |
| Art. 43 | Évaluation de la conformité, marquage CE et déclaration UE de conformité | 2027-12-02 | - |
| Art. 49 | Enregistrement dans la base de données de l'UE | 2027-12-02 | - |
| Art. 72 | Surveillance après commercialisation | 2027-12-02 | 9.1 (non commencé), A.6.2.6 (non commencé) |
| Art. 73 | Signalement des incidents graves à l'autorité | 2027-12-02 | 10.2 (non commencé), A.3.3 (non commencé), A.8.3 (documenté), A.8.4 (documenté) |

### AI-7 Mood monitor pilot (Interdit)

| AI Act | Obligation | Applicable depuis / à partir du | Travail ISO 42001 qui le prouve |
|---|---|---|---|
| Art. 5 | Arrêter ou modifier le système : cette pratique est interdite | 2025-02-02 | - |
| Art. 4 | Assurer une culture IA suffisante aux personnes qui développent ou utilisent l'IA | 2025-02-02 | 7.2 (en cours), 7.3 (non commencé), A.4.6 (en cours) |

## Préparation ISO/IEC 42001

**Maturité du système de management de l'IA : 23,5 %** sur 65 exigences applicables ; 65 actions (27 P1, 19 P2, 17 P3, 2 P4).

| Thème | Exigences | Maturité |
|---|---|---|
| Clauses 4 à 10 | 27 | 25,9 % |
| A.2 Politiques IA | 3 | 16,7 % |
| A.3 Organisation interne | 2 | 0,0 % |
| A.4 Ressources des systèmes d'IA | 5 | 25,0 % |
| A.5 Impact des systèmes d'IA | 4 | 31,2 % |
| A.6 Cycle de vie des systèmes d'IA | 9 | 16,7 % |
| A.7 Données des systèmes d'IA | 5 | 30,0 % |
| A.8 Information des parties intéressées | 4 | 31,2 % |
| A.9 Utilisation des systèmes d'IA | 3 | 16,7 % |
| A.10 Tiers et clients | 3 | 16,7 % |

## Ce que votre travail ISO 27001 vous apporte déjà

8 des 29 mesures ISO 42001 s'appuient sur une mesure ISO 27001 déjà mise en œuvre ou prouvée. Étendez-les en premier.

| ISO 42001 | Exigence | ISO 27001 | Statut ISO 27001 |
|---|---|---|---|
| A.4.2 | Ressources de chaque système d'IA documentées | A.5.9 | mis en œuvre |
| A.4.3 | Ressources de données documentées | A.5.9 | mis en œuvre |
| A.4.4 | Outils et frameworks documentés | A.5.9 | mis en œuvre |
| A.6.2.5 | Déploiement maîtrisé | A.8.32 | mis en œuvre |
| A.6.2.6 | Exploitation et surveillance après mise en service | A.8.16 | mis en œuvre |
| A.6.2.8 | Journaux d'événements enregistrés | A.8.15 | mis en œuvre |
| A.7.3 | Origine et mode d'acquisition des données documentés | A.5.33 | mis en œuvre |
| A.7.5 | Provenance des données enregistrée | A.5.33 | mis en œuvre |

## Actions ISO 42001

| Priorité | Réf. | Exigence | Aujourd'hui | Action | Responsable | Échéance |
|---|---|---|---|---|---|---|
| P1 | 4.1 | Comprendre le contexte et le rôle de l'entreprise vis-à-vis de l'IA (développeur, fournisseur, utilisateur) | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P1 | 4.2 | Savoir qui attend quoi de votre IA (clients, utilisateurs, autorités) | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-02-14 |
| P1 | 4.3 | Définir le périmètre du système de management de l'IA | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-02-14 |
| P1 | 4.4 | Mettre en place et faire vivre le système de management de l'IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P1 | 5.1 | La direction porte une IA responsable | mis en œuvre | Rassembler des preuves acceptables par un auditeur (enregistrements, journaux, captures) | à désigner | 2027-02-14 |
| P1 | 5.2 | Une politique IA approuvée | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-02-14 |
| P1 | 5.3 | Rôles et responsabilités IA attribués | en cours | Terminer le travail et le faire approuver | à désigner | 2027-02-14 |
| P1 | 6.1.1 | Prévoir les actions face aux risques et opportunités de l'IA | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-02-14 |
| P1 | 6.1.2 | Une méthode définie d'appréciation des risques IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P1 | 6.1.3 | Traitement des risques IA et déclaration d'applicabilité | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-02-14 |
| P1 | 6.1.4 | Une méthode d'évaluation de l'impact des systèmes d'IA sur les personnes et la société | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P1 | 6.2 | Des objectifs IA mesurables | en cours | Terminer le travail et le faire approuver | à désigner | 2027-02-14 |
| P1 | 6.3 | Planifier les changements du système de management de l'IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P1 | 7.1 | Des ressources pour la gouvernance de l'IA | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-02-14 |
| P1 | 7.2 | Compétence des personnes qui travaillent sur l'IA | en cours | Terminer le travail et le faire approuver | à désigner | 2027-02-14 |
| P1 | 7.3 | Le personnel connaît la politique IA et son rôle (culture IA) | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P1 | 7.4 | Planifier la communication sur l'IA | en cours | Terminer le travail et le faire approuver | à désigner | 2027-02-14 |
| P1 | 7.5 | Maîtriser les documents et enregistrements IA | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-02-14 |
| P1 | 8.1 | Planifier et maîtriser les opérations IA | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-02-14 |
| P1 | 8.2 | Réaliser les appréciations des risques IA prévues | en cours | Terminer le travail et le faire approuver | à désigner | 2027-02-14 |
| P1 | 8.3 | Mettre en œuvre le plan de traitement des risques IA | en cours | Terminer le travail et le faire approuver | à désigner | 2027-02-14 |
| P1 | 8.4 | Réaliser les évaluations d'impact IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P1 | 9.1 | Surveiller et mesurer la performance de l'IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P1 | 9.2 | Audit interne du système de management de l'IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P1 | 9.3 | Revue de direction de l'IA | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-02-14 |
| P1 | 10.1 | Amélioration continue | en cours | Terminer le travail et le faire approuver | à désigner | 2027-02-14 |
| P1 | 10.2 | Traiter les non-conformités et actions correctives | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-02-14 |
| P2 | A.2.2 | Une politique IA écrite | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.2.3 | Politique IA cohérente avec les autres politiques | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.3.2 | Rôles et responsabilités pour l'IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.3.3 | Un moyen de signaler des inquiétudes sur l'IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.4.2 | Ressources de chaque système d'IA documentées | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.4.3 | Ressources de données documentées | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.6.1.2 | Objectifs de développement responsable | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.6.1.3 | Processus de conception et développement responsables | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.6.2.2 | Exigences écrites pour chaque système d'IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.6.2.3 | Conception et développement documentés | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.6.2.4 | Vérification et validation avant mise en service | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.6.2.6 | Exploitation et surveillance après mise en service | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.6.2.7 | Documentation technique tenue à jour | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.7.2 | Règles pour les données utilisées pour développer l'IA | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.8.2 | Documentation et instructions pour les utilisateurs | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.9.3 | Objectifs d'utilisation responsable | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.9.4 | IA utilisée uniquement pour l'usage prévu | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.10.2 | Responsabilités réparties avec partenaires et fournisseurs | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P2 | A.10.3 | Fournisseurs de composants IA maîtrisés | non commencé | Décider comment le couvrir, écrire la règle ou la procédure et nommer un responsable | à désigner | 2027-03-16 |
| P3 | A.2.4 | Politique IA revue à intervalles prévus | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P3 | A.4.4 | Outils et frameworks documentés | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P3 | A.4.5 | Ressources de calcul documentées | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P3 | A.4.6 | Personnes et compétences IA documentées | en cours | Terminer le travail et le faire approuver | à désigner | 2027-04-15 |
| P3 | A.5.2 | Un processus d'évaluation d'impact de l'IA | en cours | Terminer le travail et le faire approuver | à désigner | 2027-04-15 |
| P3 | A.5.3 | Évaluations d'impact documentées et conservées | en cours | Terminer le travail et le faire approuver | à désigner | 2027-04-15 |
| P3 | A.5.4 | Impact sur les personnes et les groupes évalué | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P3 | A.5.5 | Impact sur la société évalué | en cours | Terminer le travail et le faire approuver | à désigner | 2027-04-15 |
| P3 | A.7.3 | Origine et mode d'acquisition des données documentés | en cours | Terminer le travail et le faire approuver | à désigner | 2027-04-15 |
| P3 | A.7.4 | Qualité des données définie et vérifiée | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P3 | A.7.5 | Provenance des données enregistrée | en cours | Terminer le travail et le faire approuver | à désigner | 2027-04-15 |
| P3 | A.7.6 | Préparation des données documentée | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P3 | A.8.3 | Un canal pour les signalements externes sur l'IA | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P3 | A.8.4 | Plan pour informer les utilisateurs des incidents IA | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P3 | A.8.5 | Informations dues aux parties intéressées | en cours | Terminer le travail et le faire approuver | à désigner | 2027-04-15 |
| P3 | A.9.2 | Processus d'utilisation responsable | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P3 | A.10.4 | Besoins et attentes des clients pris en compte | documenté | Le mettre en place et commencer à garder des traces | à désigner | 2027-04-15 |
| P4 | A.6.2.5 | Déploiement maîtrisé | mis en œuvre | Rassembler des preuves acceptables par un auditeur (enregistrements, journaux, captures) | à désigner | 2027-04-15 |
| P4 | A.6.2.8 | Journaux d'événements enregistrés | mis en œuvre | Rassembler des preuves acceptables par un auditeur (enregistrements, journaux, captures) | à désigner | 2027-04-15 |
