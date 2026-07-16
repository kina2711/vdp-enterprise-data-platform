# DataOps RACI và Operating Cadence

## 1. RACI

| Activity | DataOps | DE | AE | Governance/Security | Domain/BI Owner | Architect/Project Owner |
|---|---|---|---|---|---|---|
| Environment/Compose | R | C | C | C | I | A |
| CI/CD and artifacts | R | C | C | C | I | A |
| Source/CDC replay | C | R/A technical | I | C | C | I |
| dbt/publish/reconcile | C | C | R | C | A business | I |
| SLO/alert definition | R | C | C | C | A business impact | C |
| Incident command | R | R by component | R by data | R security/privacy | A use/communication | A P0 risk |
| Backup execution | R | C | C | C | I | A policy |
| Restore/DR | R | R source | R models | C security/evidence | A validation | A declaration |
| Secrets/access | R custodian | C | C | A/R policy | A purpose | I |
| Capacity/cost | R | C | C | I | C | A |
| Stateful upgrade | R | C | C | C | I | A |

## 2. Separation of duties

Artifact builder cannot alone approve production-reference promotion; requester cannot grant own restricted access; backup executor cannot alone declare restore valid; business correctness validated by owner/steward, not DataOps; security incident risk accepted by Project/Security authority.

Portfolio one-person mode uses role-hat log, delayed second pass and preferably external review for critical claim. It does not pretend multiple employees/on-call shifts exist.

## 3. Cadence

| Cadence | Activities |
|---|---|
| Per PR | fast gates, contract/security impact, evidence |
| Per publish | DQ/reconciliation/freshness/publish marker |
| Daily during active runtime | service/data health, backup status, critical alerts |
| Weekly build cadence | toil/capacity/failed jobs/exceptions/dependency review |
| Monthly-like review | SLO/error budget, access/secret/patch/cost/owner review |
| Release | full evidence, SBOM, test-reference validation, rollback |
| Scheduled game day | restore/replay/DR/failure injection |

## 4. WIP/operating rules

Không nâng major nhiều stateful components cùng lúc; không chạy scale test với release/backup; no change during active P0/P1 except containment; optional service has owner/exit criteria; planned maintenance has impact/window/rollback and alert suppression evidence.

