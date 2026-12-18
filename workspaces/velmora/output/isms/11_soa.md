# Statement of Applicability

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| ISMS-11 | 0.1 | Draft | 2027-01-15 | Security Officer | Management | Internal | ISO 27001 6.1.3 d |

**Velmora Payments** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

All 93 Annex A controls: 93 applicable, 0 not applicable. Each choice is justified by the risks it treats (risk register 04) or, for a control left out, by why it does not apply. Management approves this statement with the risk treatment plan.

| Control | Title | Applicable | Why | Status | Proof |
|---|---|---|---|---|---|
| A.5.1 | Written security policies approved and shared with staff | Yes | Good practice for this scope; baseline of the policy | In place, proven | Information Security Policy v1.2 approved by the management board; review date set for every June |
| A.5.2 | Who is responsible for what in security | Yes | Good practice for this scope; baseline of the policy | In place, proven | Security RACI matrix v1.1 and appointment letter naming the Security Officer |
| A.5.3 | No single person controls a sensitive task end to end | Yes | Good practice for this scope; baseline of the policy | In place, proven | Segregation of duties matrix; production deploys need a second approver |
| A.5.4 | Managers make sure staff follow the security rules | Yes | Good practice for this scope; baseline of the policy | In place, proven | Board minutes approving the security strategy and budget; management review minutes |
| A.5.5 | Known contacts at regulators and authorities (police, data protection, CERT) | Yes | Good practice for this scope; baseline of the policy | In place, proven | Contact list for authorities (national CSIRT; financial supervisor; data protection authority) |
| A.5.6 | Staying in touch with security communities and forums | Yes | Good practice for this scope; baseline of the policy | In place, proven | Membership of a fintech threat-sharing group; quarterly threat briefing notes |
| A.5.7 | Collecting and using information about current threats | Yes | Good practice for this scope; baseline of the policy | In place, proven | Threat intelligence process; monthly threat summary shared with IT and developers |
| A.5.8 | Security built into project management | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.5.9 | List of assets (data, systems, devices) with an owner for each | Yes | Good practice for this scope; baseline of the policy | In place, proven | Asset inventory (CMDB export) with owner and criticality for each asset |
| A.5.10 | Rules on how staff may use company data and equipment | Yes | Treats risks R11 | In place, proven | Acceptable Use Policy signed by all staff at onboarding |
| A.5.11 | Getting company assets back when people leave | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.5.12 | Sorting data by sensitivity level | Yes | Treats risks R04, R11 | In place, proven | Information Classification Standard v1.0 (4 levels) and labelling guide |
| A.5.13 | Marking documents and data with their sensitivity level | Yes | Good practice for this scope; baseline of the policy | In place, proven | Labelling rules in the classification guide; document templates carry the label |
| A.5.14 | Rules for sending or sharing data inside and outside the company | Yes | Good practice for this scope; baseline of the policy | In place, proven | Information Transfer Procedure; TLS 1.2+ enforced on all customer-facing endpoints |
| A.5.15 | Rules for who can access what, based on need | Yes | Treats risks R07 | In place, proven | Access Control Policy v1.1 (least privilege; role-based access) |
| A.5.16 | Managing user identities from creation to removal | Yes | Good practice for this scope; baseline of the policy | In place, proven | Identity lifecycle in the identity provider; one named account per person |
| A.5.17 | Protecting login secrets (passwords, keys, tokens) | Yes | Treats risks R02 | Not assessed yet |  |
| A.5.18 | Granting, reviewing and removing access rights | Yes | Treats risks R07 | In place, proven | Joiner-mover-leaver procedure; quarterly access review reports (last: Q3 2027) |
| A.5.19 | Managing security risks from suppliers | Yes | Treats risks R06-1, R06-2, R06-3 | In place, proven | Supplier Security Policy with tiering by critical or important function |
| A.5.20 | Security clauses in supplier contracts | Yes | Good practice for this scope; baseline of the policy | In place, proven | Security addendum template (audit rights; breach notice within 24h; exit clauses) signed with all tier-1 suppliers |
| A.5.21 | Security of the hardware and software supply chain | Yes | Treats risks R06-1, R06-2, R06-3 | In place, proven | Cloud and SaaS supplier review checklist; SOC 2 reports reviewed for tier-1 suppliers |
| A.5.22 | Checking suppliers over time and handling changes to their service | Yes | Treats risks R06-1, R06-2, R06-3 | In place, proven | Supplier monitoring register with yearly reassessment dates |
| A.5.23 | Security of cloud services used by the company | Yes | Treats risks R05-1, R05-2 | In progress | Cloud Use Standard approved; exit plan for the main cloud provider drafted but not yet tested |
| A.5.24 | Getting ready to handle security incidents (plan, roles) | Yes | Treats risks R10 | In place, proven | Incident Management Procedure v1.1 with roles and severity levels |
| A.5.25 | Deciding whether a security event is an incident | Yes | Good practice for this scope; baseline of the policy | In place, proven | Incident triage matrix; severity criteria aligned with DORA major-incident thresholds |
| A.5.26 | Responding to security incidents | Yes | Treats risks R10 | In place, proven | Incident response playbooks (ransomware; account takeover; data leak) |
| A.5.27 | Lessons learned after incidents | Yes | Good practice for this scope; baseline of the policy | In place, proven | Post-incident review template; lessons-learned log |
| A.5.28 | Keeping evidence after an incident | Yes | Good practice for this scope; baseline of the policy | In progress | Evidence collection guide written; forensic tooling not yet selected |
| A.5.29 | Keeping security in place during a crisis or outage | Yes | Treats risks R09 | In place, proven | Business Continuity Plan covering security during disruption |
| A.5.30 | IT ready to keep the business running after a disruption | Yes | Treats risks R01 | In progress | ICT continuity plan with RTO and RPO per service; first failover test planned for Q1 2028 |
| A.5.31 | Knowing the laws, regulations and contract terms that apply | Yes | Treats risks R10 | In place, proven | Register of legal and regulatory requirements (DORA; GDPR; PSD2) reviewed by Legal |
| A.5.32 | Respecting software licences and intellectual property | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.5.33 | Protecting records (integrity, retention, deletion) | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.5.34 | Protecting personal data and privacy (GDPR) | Yes | Treats risks R04 | In place, proven | Privacy notice; records of processing; DPIA for the payment API |
| A.5.35 | Independent review or audit of security | Yes | Good practice for this scope; baseline of the policy | In place, proven | Internal audit report 2027 by an independent consultant |
| A.5.36 | Checking that security policies and rules are followed | Yes | Good practice for this scope; baseline of the policy | In place, proven | Monthly compliance checks against policies; results in management review |
| A.5.37 | Written procedures for running systems | Yes | Good practice for this scope; baseline of the policy | In place, proven | Documented operating procedures for backups; deployments and on-call |
| A.6.1 | Background checks before hiring | Yes | Good practice for this scope; baseline of the policy | In place, proven | Background check procedure for new hires (proportionate to role) |
| A.6.2 | Security duties written in employment contracts | Yes | Good practice for this scope; baseline of the policy | In place, proven | Employment contract security clauses and confidentiality agreement |
| A.6.3 | Security awareness and training for staff | Yes | Treats risks R02, R11 | In progress | Awareness programme running; completion at 82% against a 95% target |
| A.6.4 | Consequences for breaking security rules | Yes | Good practice for this scope; baseline of the policy | In place, proven | Disciplinary process for security breaches in the staff handbook |
| A.6.5 | Security duties that continue after someone leaves or changes role | Yes | Good practice for this scope; baseline of the policy | In place, proven | Offboarding checklist covering access removal and return of equipment |
| A.6.6 | Confidentiality agreements (NDAs) with staff and partners | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.6.7 | Security rules for remote work | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.6.8 | How staff report security events | Yes | Good practice for this scope; baseline of the policy | In place, proven | Security event reporting channel (email alias and chat channel) announced to all staff |
| A.7.1 | Physical boundaries around sensitive areas | Yes | Good practice for this scope; baseline of the policy | In place, proven | Office badge access; data-centre perimeter inherited from the cloud provider (SOC 2 report reviewed) |
| A.7.2 | Controlling who enters buildings and rooms | Yes | Good practice for this scope; baseline of the policy | In place, proven | Badge entry logs; visitor sign-in and escort rule |
| A.7.3 | Securing offices and rooms | Yes | Good practice for this scope; baseline of the policy | In place, proven | Server room removed; office holds no production systems |
| A.7.4 | Watching premises (alarms, cameras) | Yes | Good practice for this scope; baseline of the policy | In place, proven | Office alarm and CCTV at entrances; cloud data-centre monitoring inherited from the provider |
| A.7.5 | Protection against fire, flood and other physical threats | Yes | Good practice for this scope; baseline of the policy | In place, proven | Cloud provider multi-zone hosting for environmental threats (provider SOC 2 report) |
| A.7.6 | Rules for working in secure areas | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.7.7 | Clear desk and clear screen | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.7.8 | Placing and protecting equipment | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.7.9 | Security of devices used outside the office | Yes | Treats risks R13 | Not assessed yet |  |
| A.7.10 | Handling and protecting storage media (USB, disks) | Yes | Good practice for this scope; baseline of the policy | In place, proven | Storage Media Procedure; USB storage blocked on managed laptops |
| A.7.11 | Power, cooling and other utilities | Yes | Good practice for this scope; baseline of the policy | In place, proven | Office UPS for network equipment; supporting utilities in data centres inherited from the provider |
| A.7.12 | Protecting network and power cables | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.7.13 | Maintaining equipment | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.7.14 | Wiping or destroying equipment before disposal or reuse | Yes | Good practice for this scope; baseline of the policy | In place, proven | Device wipe procedure and disposal certificates from the recycling supplier |
| A.8.1 | Securing laptops, phones and other user devices | Yes | Treats risks R13 | In place, proven | Laptop management: disk encryption; screen lock and remote wipe enforced |
| A.8.2 | Limiting and controlling admin rights | Yes | Treats risks R07 | In place, proven | Privileged access register; admin accounts separate from daily accounts |
| A.8.3 | Restricting access to data to the people who need it | Yes | Good practice for this scope; baseline of the policy | In place, proven | Access to customer data limited by role in the payment platform; access logged |
| A.8.4 | Controlling access to source code | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.8.5 | Strong login methods (MFA, passwords, keys) | Yes | Treats risks R02 | In place, proven | MFA enforced through the identity provider for all staff and admin access |
| A.8.6 | Making sure systems have enough capacity | Yes | Good practice for this scope; baseline of the policy | In place, proven | Capacity monitoring dashboards with alerts on CPU; memory and storage |
| A.8.7 | Protection against malware | Yes | Treats risks R01 | In place, proven | Endpoint protection deployed on all laptops; managed centrally |
| A.8.8 | Finding and fixing technical vulnerabilities (patching) | Yes | Treats risks R08 | In place, proven | Vulnerability Management Procedure with fix deadlines by severity; weekly scan reports |
| A.8.9 | Secure, documented system configurations | Yes | Treats risks R05-1, R05-2 | In place, proven | Configuration baselines for servers and laptops; drift checks monthly |
| A.8.10 | Deleting data when it is no longer needed | Yes | Good practice for this scope; baseline of the policy | In place, proven | Data retention schedule; automated deletion of expired transaction data |
| A.8.11 | Hiding or anonymising sensitive data (masking) | Yes | Treats risks R04 | In progress | Masking of customer data in the staging environment covers 2 of 3 databases |
| A.8.12 | Preventing data leaks | Yes | Treats risks R03 | Not assessed yet |  |
| A.8.13 | Backups and restore tests | Yes | Treats risks R01, R09 | In place, proven | Backup Policy; daily encrypted backups; quarterly restore test reports |
| A.8.14 | Redundant systems to avoid a single point of failure | Yes | Treats risks R09 | In progress | Second cloud region set up for the payment API; failover not yet tested |
| A.8.15 | Recording events in logs | Yes | Good practice for this scope; baseline of the policy | In place, proven | Central log platform; 12-month retention for security logs |
| A.8.16 | Watching systems and networks for unusual activity | Yes | Treats risks R03 | In place, proven | Alert rules for suspicious logins and privilege changes; on-call rota |
| A.8.17 | Synchronised clocks on all systems | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.8.18 | Limiting powerful admin tools and utilities | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.8.19 | Controlling software installed on production systems | Yes | Treats risks R08 | In place, proven | Software installation restricted to an approved catalogue on managed laptops |
| A.8.20 | Securing networks | Yes | Good practice for this scope; baseline of the policy | In place, proven | Network segmentation between production; staging and office networks |
| A.8.21 | Security of network services (firewalls, VPN, providers) | Yes | Good practice for this scope; baseline of the policy | In place, proven | Network service security: managed firewall rules reviewed quarterly |
| A.8.22 | Separating networks into zones | Yes | Good practice for this scope; baseline of the policy | In place, proven | Network segmentation (see A.8.20); separate VPC per environment |
| A.8.23 | Filtering access to websites | Yes | Good practice for this scope; baseline of the policy | In place, proven | DNS filtering on managed laptops; malicious category blocking |
| A.8.24 | Using encryption and managing keys | Yes | Treats risks R03, R13 | In place, proven | Cryptography Standard; data encrypted at rest (AES-256) and in transit (TLS 1.2+) |
| A.8.25 | Security built into every step of development | Yes | Good practice for this scope; baseline of the policy | In place, proven | Secure Development Policy covering the whole development lifecycle |
| A.8.26 | Security requirements for applications | Yes | Good practice for this scope; baseline of the policy | In place, proven | Security requirements checklist in every new feature ticket |
| A.8.27 | Secure design principles for systems | Yes | Good practice for this scope; baseline of the policy | In place, proven | Architecture review checklist for new services |
| A.8.28 | Writing secure code | Yes | Good practice for this scope; baseline of the policy | Not started | No secure coding standard yet; planned with the developer training in 2028 |
| A.8.29 | Security testing before release | Yes | Good practice for this scope; baseline of the policy | In place, proven | CI pipeline security gates (SAST; dependency scan; secret scan); yearly penetration test |
| A.8.30 | Security of outsourced development | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.8.31 | Keeping development, test and production apart | Yes | Good practice for this scope; baseline of the policy | In place, proven | Separate development; staging and production environments with separate accounts |
| A.8.32 | Controlling changes to systems | Yes | Treats risks R05-1, R05-2 | In place, proven | Change Management Procedure; changes approved in the ticketing tool |
| A.8.33 | Protecting test data | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |
| A.8.34 | Protecting systems during audits and tests | Yes | Good practice for this scope; baseline of the policy | Not assessed yet |  |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2027-01-15 | First draft from the assistant | Security Officer |
| 1.0 | | Approved by management | |
