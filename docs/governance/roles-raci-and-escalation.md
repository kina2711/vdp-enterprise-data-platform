# Vai trò, RACI và Escalation

## 1. Role definitions

| Role | Accountabilities | Không được ủy quyền hoàn toàn |
|---|---|---|
| Project/Executive Owner | risk appetite, scope, critical acceptance | Critical risk acceptance |
| Data Owner | business meaning, authorized use, quality threshold, access/retention approval | Accountability cho domain asset |
| Data Steward | glossary/CDE/rule/metadata, exception triage, quality follow-up | Daily stewardship |
| Data Architect | canonical model, interoperability, grain/key/time, standards | Cross-domain architecture integrity |
| Data Custodian/DataOps | storage, backup, technical access, audit delivery | Platform control execution |
| Data Producer | source contract, change notice, source completeness | Producer-side correctness |
| DE/AE | ingestion/model/test/lineage implementation | Code/data evidence |
| Security/Privacy | threat, access, masking, incident/privacy control | Security policy interpretation |
| BI/Analytics Owner | metric/dashboard consumer contract, action/use | Semantic presentation correctness |
| Data Consumer | use within purpose, report issue, respect interpretation | Responsible usage |

## 2. Domain ownership đề xuất

| Domain | Data Owner | Steward | Technical owner | Critical decisions |
|---|---|---|---|---|
| Booking/Operations | Operations Owner | Operations Steward | DE/AE | state/SLA, branch/employee roles |
| Customer/Identity | Customer Owner | Customer Identity Steward | AE | merge/unmerge, survivorship, consent |
| Loyalty/Service Card | Loyalty Owner | Loyalty Steward | AE/DE | entitlement, tier, expiry/recovery |
| Sales/Marketing | Sales/Marketing Owners | Commercial Steward | AE | attribution, channel/campaign taxonomy |
| Finance | Finance Owner | Finance Steward | AE/DE | signed revenue, cash-in, cost, close/restatement |
| Inventory/Supply | Supply Chain Owner | Inventory Steward | AE/DE | ownership, movement, FIFO, adjustment |
| HR/Workforce | HR Owner | HR Steward | DE/AE | employee identity, assignment, access/retention |
| BI/Semantic | Business Metric Owner | Analytics Steward | AE/BI | formula/version/parity/deprecation |

## 3. RACI matrix

| Activity | Owner | Steward | Architect | DE/AE | DataOps | Security | Consumer |
|---|---|---|---|---|---|---|---|
| Approve definition/CDE | A | R | C | C | I | C | C |
| Approve grain/key/time | C | C | A/R | R | I | I | C |
| Approve access/purpose | A | R | I | I | R | C/R | I |
| Implement contract/tests | C | C | A | R | C | C | I |
| Classify data | A | R | C | C | I | C | I |
| Set DQ threshold | A | R | C | R | C | I | C |
| Triage DQ incident | A | R | C | R | R | C | I |
| Approve breaking change | A | R | C/A cross-domain | R | C | C | C |
| Approve retention/delete | A | R | I | C | R | C/A privacy | I |
| Certify lineage | C | R | A | R | C | I | I |
| Retire asset | A | R | C | R | C | C | C |

## 4. Segregation of duties

- Người viết rule critical không là người duy nhất phê duyệt meaning và threshold.
- Người xin quyền restricted không tự cấp quyền.
- DataOps có thể execute delete/restore nhưng Data Owner/Privacy phê duyệt scope.
- Finance period restatement cần Finance Owner + technical evidence.
- Identity merge/unmerge critical cần steward decision và audit; automated engine chỉ đề xuất.

Portfolio một người dùng `role_performed_as`, timestamp và self-review checklist; critical item phải có delayed second-pass hoặc external review evidence trước khi gọi production-ready.

## 5. Escalation

| Trigger | Tới | Thời hạn mục tiêu | Hành động |
|---|---|---|---|
| P0 leakage/corrupt critical financial data | Project Owner + Security + Domain Owner | ngay lập tức | contain access/publish, preserve evidence |
| P1 critical contract/DQ outage | Domain Owner + DataOps/Architect | trong SLO | stop publish, last-known-good, incident |
| Cross-domain definition conflict | Governance Council | trước release | decision record/temporary qualified metric |
| Owner không phản hồi | Project Owner | sau SLA | asset remains protected/not published |
| Exception hết hạn | approving authority | trước expiry | close, renew with evidence, hoặc block |

