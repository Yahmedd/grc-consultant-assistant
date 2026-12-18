# Déclaration d'applicabilité

| Réf. | Version | Statut | Date | Propriétaire | Approbateur | Classification | Couvre |
|---|---|---|---|---|---|---|---|
| ISMS-11 | 0.1 | Projet | 2027-01-15 | Responsable sécurité | Direction | Interne | ISO 27001 6.1.3 d |

**Velmora Payments** · client fictif (démonstration)

> Projet préparé par l'assistant à partir des réponses du client. À relire, adapter puis faire approuver : il ne devient la version 1.0 qu'après signature d'une personne.

Les 93 mesures de l'annexe A : 93 applicables, 0 non applicables. Chaque choix est justifié par les risques traités (registre des risques 04) ou, pour une mesure écartée, par la raison de son exclusion. La direction approuve cette déclaration avec le plan de traitement des risques.

| Mesure | Intitulé | Applicable | Justification | Statut | Preuve |
|---|---|---|---|---|---|
| A.5.1 | Politiques de sécurité écrites, approuvées et diffusées | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Information Security Policy v1.2 approved by the management board; review date set for every June |
| A.5.2 | Qui est responsable de quoi en sécurité | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Security RACI matrix v1.1 and appointment letter naming the Security Officer |
| A.5.3 | Personne ne maîtrise seul une tâche sensible de bout en bout | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Segregation of duties matrix; production deploys need a second approver |
| A.5.4 | Les managers font respecter les règles de sécurité | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Board minutes approving the security strategy and budget; management review minutes |
| A.5.5 | Contacts connus auprès des autorités (police, CNIL, CERT) | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Contact list for authorities (national CSIRT; financial supervisor; data protection authority) |
| A.5.6 | Lien avec les communautés et forums de sécurité | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Membership of a fintech threat-sharing group; quarterly threat briefing notes |
| A.5.7 | Collecter et utiliser le renseignement sur les menaces | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Threat intelligence process; monthly threat summary shared with IT and developers |
| A.5.8 | Sécurité intégrée à la gestion de projet | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.5.9 | Inventaire des actifs (données, systèmes, matériels) avec un propriétaire | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Asset inventory (CMDB export) with owner and criticality for each asset |
| A.5.10 | Règles d'usage des données et équipements de l'entreprise | Oui | Traite les risques R11 | En place, prouvée | Acceptable Use Policy signed by all staff at onboarding |
| A.5.11 | Récupérer le matériel de l'entreprise au départ des personnes | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.5.12 | Classer les données par niveau de sensibilité | Oui | Traite les risques R04, R11 | En place, prouvée | Information Classification Standard v1.0 (4 levels) and labelling guide |
| A.5.13 | Marquer documents et données avec leur niveau de sensibilité | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Labelling rules in the classification guide; document templates carry the label |
| A.5.14 | Règles d'envoi et de partage de données en interne et à l'extérieur | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Information Transfer Procedure; TLS 1.2+ enforced on all customer-facing endpoints |
| A.5.15 | Règles d'accès selon le besoin | Oui | Traite les risques R07 | En place, prouvée | Access Control Policy v1.1 (least privilege; role-based access) |
| A.5.16 | Gérer les identités de la création à la suppression | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Identity lifecycle in the identity provider; one named account per person |
| A.5.17 | Protéger les secrets d'authentification (mots de passe, clés, jetons) | Oui | Traite les risques R02 | Pas encore évaluée |  |
| A.5.18 | Attribuer, revoir et retirer les droits d'accès | Oui | Traite les risques R07 | En place, prouvée | Joiner-mover-leaver procedure; quarterly access review reports (last: Q3 2027) |
| A.5.19 | Gérer les risques de sécurité liés aux fournisseurs | Oui | Traite les risques R06-1, R06-2, R06-3 | En place, prouvée | Supplier Security Policy with tiering by critical or important function |
| A.5.20 | Clauses de sécurité dans les contrats fournisseurs | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Security addendum template (audit rights; breach notice within 24h; exit clauses) signed with all tier-1 suppliers |
| A.5.21 | Sécurité de la chaîne d'approvisionnement matériel et logiciel | Oui | Traite les risques R06-1, R06-2, R06-3 | En place, prouvée | Cloud and SaaS supplier review checklist; SOC 2 reports reviewed for tier-1 suppliers |
| A.5.22 | Suivre les fournisseurs dans le temps et gérer les changements de service | Oui | Traite les risques R06-1, R06-2, R06-3 | En place, prouvée | Supplier monitoring register with yearly reassessment dates |
| A.5.23 | Sécurité des services cloud utilisés | Oui | Traite les risques R05-1, R05-2 | En cours | Cloud Use Standard approved; exit plan for the main cloud provider drafted but not yet tested |
| A.5.24 | Se préparer à gérer les incidents (plan, rôles) | Oui | Traite les risques R10 | En place, prouvée | Incident Management Procedure v1.1 with roles and severity levels |
| A.5.25 | Décider si un événement est un incident | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Incident triage matrix; severity criteria aligned with DORA major-incident thresholds |
| A.5.26 | Répondre aux incidents de sécurité | Oui | Traite les risques R10 | En place, prouvée | Incident response playbooks (ransomware; account takeover; data leak) |
| A.5.27 | Tirer les leçons des incidents | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Post-incident review template; lessons-learned log |
| A.5.28 | Conserver les preuves après un incident | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En cours | Evidence collection guide written; forensic tooling not yet selected |
| A.5.29 | Maintenir la sécurité pendant une crise ou une panne | Oui | Traite les risques R09 | En place, prouvée | Business Continuity Plan covering security during disruption |
| A.5.30 | Informatique prête à assurer la continuité après une perturbation | Oui | Traite les risques R01 | En cours | ICT continuity plan with RTO and RPO per service; first failover test planned for Q1 2028 |
| A.5.31 | Connaître les lois, règlements et obligations contractuelles applicables | Oui | Traite les risques R10 | En place, prouvée | Register of legal and regulatory requirements (DORA; GDPR; PSD2) reviewed by Legal |
| A.5.32 | Respecter les licences logicielles et la propriété intellectuelle | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.5.33 | Protéger les enregistrements (intégrité, conservation, suppression) | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.5.34 | Protéger les données personnelles et la vie privée (RGPD) | Oui | Traite les risques R04 | En place, prouvée | Privacy notice; records of processing; DPIA for the payment API |
| A.5.35 | Revue ou audit indépendant de la sécurité | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Internal audit report 2027 by an independent consultant |
| A.5.36 | Vérifier le respect des politiques et règles de sécurité | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Monthly compliance checks against policies; results in management review |
| A.5.37 | Procédures d'exploitation écrites | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Documented operating procedures for backups; deployments and on-call |
| A.6.1 | Vérifications avant embauche | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Background check procedure for new hires (proportionate to role) |
| A.6.2 | Obligations de sécurité dans les contrats de travail | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Employment contract security clauses and confidentiality agreement |
| A.6.3 | Sensibilisation et formation du personnel | Oui | Traite les risques R02, R11 | En cours | Awareness programme running; completion at 82% against a 95% target |
| A.6.4 | Sanctions en cas de non-respect des règles | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Disciplinary process for security breaches in the staff handbook |
| A.6.5 | Obligations qui continuent après un départ ou un changement de poste | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Offboarding checklist covering access removal and return of equipment |
| A.6.6 | Accords de confidentialité avec le personnel et les partenaires | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.6.7 | Règles de sécurité du télétravail | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.6.8 | Comment le personnel signale les événements de sécurité | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Security event reporting channel (email alias and chat channel) announced to all staff |
| A.7.1 | Périmètres physiques autour des zones sensibles | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Office badge access; data-centre perimeter inherited from the cloud provider (SOC 2 report reviewed) |
| A.7.2 | Contrôler qui entre dans les bâtiments et les salles | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Badge entry logs; visitor sign-in and escort rule |
| A.7.3 | Sécuriser bureaux et salles | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Server room removed; office holds no production systems |
| A.7.4 | Surveiller les locaux (alarmes, caméras) | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Office alarm and CCTV at entrances; cloud data-centre monitoring inherited from the provider |
| A.7.5 | Protection contre l'incendie, l'inondation et autres menaces physiques | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Cloud provider multi-zone hosting for environmental threats (provider SOC 2 report) |
| A.7.6 | Règles de travail en zone sécurisée | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.7.7 | Bureau et écran propres | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.7.8 | Emplacement et protection du matériel | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.7.9 | Sécurité des appareils utilisés hors des locaux | Oui | Traite les risques R13 | Pas encore évaluée |  |
| A.7.10 | Gérer et protéger les supports de stockage (clés USB, disques) | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Storage Media Procedure; USB storage blocked on managed laptops |
| A.7.11 | Électricité, climatisation et autres servitudes | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Office UPS for network equipment; supporting utilities in data centres inherited from the provider |
| A.7.12 | Protéger les câbles réseau et électriques | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.7.13 | Maintenance du matériel | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.7.14 | Effacer ou détruire le matériel avant mise au rebut ou réemploi | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Device wipe procedure and disposal certificates from the recycling supplier |
| A.8.1 | Sécuriser ordinateurs portables, téléphones et autres terminaux | Oui | Traite les risques R13 | En place, prouvée | Laptop management: disk encryption; screen lock and remote wipe enforced |
| A.8.2 | Limiter et contrôler les droits d'administration | Oui | Traite les risques R07 | En place, prouvée | Privileged access register; admin accounts separate from daily accounts |
| A.8.3 | Restreindre l'accès aux données à ceux qui en ont besoin | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Access to customer data limited by role in the payment platform; access logged |
| A.8.4 | Contrôler l'accès au code source | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.8.5 | Authentification forte (MFA, mots de passe, clés) | Oui | Traite les risques R02 | En place, prouvée | MFA enforced through the identity provider for all staff and admin access |
| A.8.6 | S'assurer que les systèmes ont assez de capacité | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Capacity monitoring dashboards with alerts on CPU; memory and storage |
| A.8.7 | Protection contre les logiciels malveillants | Oui | Traite les risques R01 | En place, prouvée | Endpoint protection deployed on all laptops; managed centrally |
| A.8.8 | Détecter et corriger les vulnérabilités techniques (correctifs) | Oui | Traite les risques R08 | En place, prouvée | Vulnerability Management Procedure with fix deadlines by severity; weekly scan reports |
| A.8.9 | Configurations sécurisées et documentées | Oui | Traite les risques R05-1, R05-2 | En place, prouvée | Configuration baselines for servers and laptops; drift checks monthly |
| A.8.10 | Supprimer les données qui ne sont plus nécessaires | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Data retention schedule; automated deletion of expired transaction data |
| A.8.11 | Masquer ou anonymiser les données sensibles | Oui | Traite les risques R04 | En cours | Masking of customer data in the staging environment covers 2 of 3 databases |
| A.8.12 | Prévenir les fuites de données | Oui | Traite les risques R03 | Pas encore évaluée |  |
| A.8.13 | Sauvegardes et tests de restauration | Oui | Traite les risques R01, R09 | En place, prouvée | Backup Policy; daily encrypted backups; quarterly restore test reports |
| A.8.14 | Systèmes redondants pour éviter un point de défaillance unique | Oui | Traite les risques R09 | En cours | Second cloud region set up for the payment API; failover not yet tested |
| A.8.15 | Enregistrer les événements dans des journaux | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Central log platform; 12-month retention for security logs |
| A.8.16 | Surveiller systèmes et réseaux pour détecter les anomalies | Oui | Traite les risques R03 | En place, prouvée | Alert rules for suspicious logins and privilege changes; on-call rota |
| A.8.17 | Horloges synchronisées sur tous les systèmes | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.8.18 | Limiter les outils d'administration puissants | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.8.19 | Contrôler les logiciels installés en production | Oui | Traite les risques R08 | En place, prouvée | Software installation restricted to an approved catalogue on managed laptops |
| A.8.20 | Sécuriser les réseaux | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Network segmentation between production; staging and office networks |
| A.8.21 | Sécurité des services réseau (pare-feux, VPN, fournisseurs) | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Network service security: managed firewall rules reviewed quarterly |
| A.8.22 | Séparer les réseaux en zones | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Network segmentation (see A.8.20); separate VPC per environment |
| A.8.23 | Filtrage de l'accès web | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | DNS filtering on managed laptops; malicious category blocking |
| A.8.24 | Utiliser le chiffrement et gérer les clés | Oui | Traite les risques R03, R13 | En place, prouvée | Cryptography Standard; data encrypted at rest (AES-256) and in transit (TLS 1.2+) |
| A.8.25 | Sécurité à chaque étape du développement | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Secure Development Policy covering the whole development lifecycle |
| A.8.26 | Exigences de sécurité des applications | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Security requirements checklist in every new feature ticket |
| A.8.27 | Principes de conception sécurisée des systèmes | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Architecture review checklist for new services |
| A.8.28 | Écrire du code sécurisé | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Non commencée | No secure coding standard yet; planned with the developer training in 2028 |
| A.8.29 | Tests de sécurité avant mise en production | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | CI pipeline security gates (SAST; dependency scan; secret scan); yearly penetration test |
| A.8.30 | Sécurité du développement externalisé | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.8.31 | Séparer développement, test et production | Oui | Bonne pratique pour ce périmètre ; socle de la politique | En place, prouvée | Separate development; staging and production environments with separate accounts |
| A.8.32 | Maîtriser les changements sur les systèmes | Oui | Traite les risques R05-1, R05-2 | En place, prouvée | Change Management Procedure; changes approved in the ticketing tool |
| A.8.33 | Protéger les données de test | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |
| A.8.34 | Protéger les systèmes pendant les audits et tests | Oui | Bonne pratique pour ce périmètre ; socle de la politique | Pas encore évaluée |  |

## Historique des versions

| Version | Date | Modification | Par |
|---|---|---|---|
| 0.1 | 2027-01-15 | Premier projet issu de l’assistant | Responsable sécurité |
| 1.0 | | Approuvé par la direction | |
