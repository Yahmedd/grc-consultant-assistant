# EBIOS RM: Strategic scenarios and ecosystem

| ID | Version | Status | Date | Owner | Approver | Classification | Covers |
|---|---|---|---|---|---|---|---|
| EBIOS-03 | 0.1 | Draft | 2026-12-18 | CEO (acting security lead) | Management | Internal | EBIOS RM workshop 3, ISO 27001 A.5.19-A.5.22 |

**Brightlane AI** · fictional client (demo)

> Draft prepared by the assistant from the client's answers. Review it, adapt it, then have it approved: it becomes version 1.0 only after a person signs.

The attacker rarely comes in through the front door: suppliers, partners and tools are often easier. Each stakeholder is scored 1 to 4: how much the company depends on it, how far it reaches into the systems, how mature its security is, and how much it can be trusted. Threat level = (dependency × penetration) ÷ (maturity × trust). From 2: danger zone; from 1: under control; below 1: watch.

## Ecosystem map

| Stakeholder | Category | Dependency | Penetration | Maturity | Trust | Threat | Zone | Status |
|---|---|---|---|---|---|---|---|---|
| ⚠ **Open-source model and dataset hubs** | Open-source source | 3 | 2 | 1 | 2 | 3 | Danger: act now | [TO CONFIRM in workshop] |
| Enterprise customers with API access | Customer | 2 | 3 | 2 | 2 | 1.5 | Control: keep under watch | [TO CONFIRM in workshop] |
| Data labelling contractors | Supplier | 2 | 3 | 2 | 2 | 1.5 | Control: keep under watch | [TO CONFIRM in workshop] |
| Google | Cloud or technology vendor | 4 | 3 | 3 | 3 | 1.33 | Control: keep under watch | [TO CONFIRM in workshop] |
| Linux | Cloud or technology vendor | 2 | 3 | 3 | 3 | 0.67 | Watch: acceptable | [TO CONFIRM in workshop] |
| GitLab | Cloud or technology vendor | 2 | 3 | 3 | 3 | 0.67 | Watch: acceptable | [TO CONFIRM in workshop] |
| Cloudflare | Cloud or technology vendor | 2 | 3 | 3 | 3 | 0.67 | Watch: acceptable | [TO CONFIRM in workshop] |
| Apple | Cloud or technology vendor | 2 | 2 | 3 | 3 | 0.44 | Watch: acceptable | [TO CONFIRM in workshop] |
| Python | Cloud or technology vendor | 2 | 2 | 3 | 3 | 0.44 | Watch: acceptable | [TO CONFIRM in workshop] |

Most dangerous: Open-source model and dataset hubs.

## Strategic scenarios

| ID | Risk source and objective | Scenario | Through | Feared events | Severity | Status |
|---|---|---|---|---|---|---|
| SS1 | SR1 Competitor or industrial spy | The competitor steals the model weights through a stolen cloud or code-repository account | Google, direct attack | FE2, FE6 | G4 | [TO CONFIRM in workshop] |
| SS2 | SR2 Organised cybercrime group | The group exploits a flaw in an internet-facing service, copies data, then threatens to publish it | Google, direct attack | FE3, FE1 | G4 | [TO CONFIRM in workshop] |
| SS3 | SR3 Supply chain attacker | The attacker plants malicious code through the build pipeline or a poisoned open-source model, which reaches customers | Open-source model and dataset hubs, Google | FE5, FE4 | G4 | [TO CONFIRM in workshop] |
| SS4 | SR4 Departing employee | A departing employee copies models and code to a personal account | direct attack | FE2, FE6 | G4 | [TO CONFIRM in workshop] |

## Ecosystem security measures

For each stakeholder in the danger zone, measures that lower its threat level (raise maturity or trust, or reduce penetration).

| Stakeholder | Measure | ISO 27001 Annex A |
|---|---|---|
| Open-source model and dataset hubs | Signed builds; dependencies and outside models checked before release; protected branches | A.8.28, A.8.32, A.5.21 |

## Version history

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-18 | First draft from the assistant | CEO (acting security lead) |
| 1.0 | | Approved by management | |
