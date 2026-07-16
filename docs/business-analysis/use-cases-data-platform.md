# Use Cases — Enterprise Data Platform

| ID | Actor | Goal | Main outcome | Critical exception/acceptance |
|---|---|---|---|---|
| UC-DP-001 | Data Producer | Register/change source contract | versioned authority/schema/change semantics | breaking change blocked without consumer migration |
| UC-DP-002 | DE | Ingest CDC/incremental/API/file | complete replayable raw data | delete/late/duplicate/schema/API pagination tested |
| UC-DP-003 | AE | Build/publish model | governed atomic facts/marts | grain/key/time/DQ/reconciliation required |
| UC-DP-004 | Steward | Certify asset/CDE | owner/definition/lineage/quality/access/retention | missing authority keeps protected |
| UC-DP-005 | Identity Steward | Review merge/unmerge | audited identity graph correction | ambiguous phone not auto-merge |
| UC-DP-006 | Finance Owner | Approve financial rule/restatement | versioned cash-in/refund/cost semantics | no publish with incomplete cost/unapproved allocation |
| UC-DP-007 | Analyst | Diagnose anomaly | driver/root-cause/exception/action path | no raw/staging access/local KPI truth |
| UC-DP-008 | BI Architect | Release dashboard | semantic/RLS parity and UAT | failed parity blocks report |
| UC-DP-009 | DataOps | Release platform | immutable artifacts/evidence/LKG | migration/security/recovery no-go gates |
| UC-DP-010 | DataOps | Restore/replay | reconciled service/data within target | service-up alone not success |
| UC-DP-011 | Security | Grant/revoke/review access | purpose/time-bound least privilege | negative tests/audit required |
| UC-DP-012 | Governance | Handle DQ incident/exception | containment/remediation/PIR | waiver owner/expiry/compensating control |
| UC-DP-013 | Marketing Owner | Evaluate campaign | lead→booking→sale→margin with attribution caveat | platform conversion ≠ causal/profit truth |
| UC-DP-014 | Loyalty Owner | Evaluate retention/program | cohort/RFM/tier/card economics | identity/refund/effective rule required |
| UC-DP-015 | Inventory Owner | Diagnose stock exception | movement→position→aging/OOS/reorder action | snapshot non-additive/ownership/FIFO rule |
| UC-DP-016 | ML Researcher | Build offline dataset | point-in-time curated versioned dataset | no model training/PII/future leakage |

Mỗi use case được chi tiết hóa thành requirement/rule/source/model/test trong RTM; các owner-blocked semantics không được BA tự phê duyệt.

