# Ownership và change control

## 1. CODEOWNERS design

Project hiện một người có thể kiêm nhiều role, nhưng file vẫn ghi role ownership để mô phỏng enterprise accountability và tránh “owner = ai cũng được”. GitHub handle thật được điền ở scaffold.

| Path | Accountable role | Required consult |
|---|---|---|
| `/contracts/` | Data Architect | Producer owner, Governance, consumers |
| `/synthetic-data/` | Principal DE | BA/domain steward, Governance |
| `/ingestion/` | Principal DE | Source owner, DataOps |
| `/orchestration/` | DataOps Lead | DE/AE affected |
| `/transform/dbt/models/core/` | Data Architect | AE, domain steward |
| `/transform/dbt/models/marts/` | Analytics Engineering Lead | Business owner/BI |
| `/semantic/` | BI Architect/AE | Metric owner, Governance |
| `/bi/` | BI Architect | Business owner, AE, Security |
| `/delivery/` | Integration Owner | Consumer owner, Security |
| `/infrastructure/` | DataOps/Solution Architect | Security, workload owner |
| `/governance/` | Governance Lead | Data owner/steward |
| `/security/` | Security/DataOps | Governance, service owner |
| `/observability/` | DataOps | Domain/data product owner |
| `/docs/decisions/` | Principal Architect | Affected owner |

## 2. Approval matrix

| Change class | Minimum approval |
|---|---|
| Non-breaking implementation | Module owner |
| Source/event schema additive | Contract owner + affected consumer owner |
| Breaking schema/grain/delete behavior | Architect + producer + all published consumer owners |
| KPI/formula/time/currency change | Business metric owner + AE + BI |
| Classification/access/masking | Governance + Security + data owner |
| SLO/RPO/RTO | Business owner + DataOps + Architect |
| Major dependency/runtime topology | ADR approver + DataOps/Security |
| Backup/retention/delete policy | Governance + DataOps + owner |

## 3. Change statuses

`Draft → Proposed → Approved → Implemented → Verified → Released → Deprecated/Superseded`.

Document approval không tự chuyển thành Implemented; code merged không tự chuyển thành Verified; local demo không tự chuyển thành Production-ready.

## 4. Exception process

Exception phải có control bị bỏ qua, lý do, risk, scope, compensating control, owner, expiry và issue. Không có permanent waiver vô chủ.

## 5. Generated ownership files

`governance/ownership/data-products.yml` là registry machine-readable cho data product; `.github/CODEOWNERS` route code review. Hai file giải quyết hai mục đích, không đồng nhất code owner với business data owner.

## 6. Solo-project role switching

Khi một người kiêm Architect/DE/AE/DataOps/BI, PR checklist yêu cầu self-review theo từng role và lưu decision evidence. Với critical security/KPI claim, ưu tiên external review hoặc delayed second-pass trước release.
