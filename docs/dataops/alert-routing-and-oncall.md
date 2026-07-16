# Alert Routing và On-call

## 1. Alert payload

`[severity][environment][data product/service]` symptom, business impact, affected window/data-as-of, SLO/control, owner, runbook, dashboard/evidence link, dedup key và acknowledged status. No PII/payload/secret.

## 2. Routing

| Alert class | Primary | Secondary | Business notification |
|---|---|---|---|
| Platform/service/disk/backup | DataOps | component owner | impacted domain if SLO risk |
| Ingestion/CDC/API | DE | DataOps/source owner | domain owner |
| dbt/DQ/reconciliation | AE/Steward | DE/DataOps | business owner |
| Identity/privacy/security | Security/Identity Steward | DataOps/Owner | Project Owner immediately |
| BI/semantic parity | BI/AE | DataOps | metric owner |
| Cost/toil | Project Owner/DataOps | Architect | optional service owner |

## 3. Solo portfolio mode

Không giả lập 24x7 pager. Local/portfolio uses business-hours notification and scheduled health review, except actively running release/game day. Production-reference on-call coverage remains an explicit staffing gap. Documentation states persona and expected response, not fake team.

## 4. Noise control

Group downstream symptoms under root dependency; inhibit freshness alert briefly during known upstream incident while preserving SLO event; dedup by asset/window; rate limit repeats; maintenance windows require approval; recovery notification once. No blanket silence for P0.

## 5. Escalation

P0 immediate contain/project owner; P1 within proposed operational response plan; P2 ticket/business-hours; P3 trend/backlog. Exact acknowledgment targets require staffing authority in implementation. Unacknowledged/escalated alert records evidence.

## 6. Alert quality review

Track fired/actioned/false-positive/no-owner/duplicate/auto-resolved, MTTD/ack/MTTR and runbook usefulness. Delete/tune alert that never leads action; add missing prevention test after incident.

## 7. Testing

Rule syntax, synthetic series unit, failure injection, route receiver, dedup/inhibit, maintenance, resolved event, runbook/link, redaction and disabled optional profile behavior.

