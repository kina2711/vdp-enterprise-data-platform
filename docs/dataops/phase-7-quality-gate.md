# Cổng chất lượng Phase 7 — DataOps

**Mã cổng:** G7  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** `ĐÃ ĐẠT — ĐƯỢC CHỦ DỰ ÁN PHÊ DUYỆT`  
**Ngày phê duyệt:** 16/07/2026  
**Bằng chứng phê duyệt:** Phản hồi `CONFIRM PHASE 7` của chủ dự án.  
**Điều kiện sang Phase 8:** Đã thỏa mãn. G7 phê duyệt operating design; không biến target SLO/RPO/RTO, backup/DR, HA, security hoặc performance thành proven claim khi chưa có runtime drill.

## 1. Gate checklist

| ID | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| G7-01 | G6 governance baseline đã được phê duyệt | ĐẠT | Phase 6 gate |
| G7-02 | DataOps principles/ownership/toil/claim levels rõ | ĐẠT | operating model/RACI |
| G7-03 | Local/CI/test-reference/production-reference tách rõ | ĐẠT | environment strategy |
| G7-04 | Compose profiles/dependencies/networks/volumes/reset rõ | ĐẠT | profile design |
| G7-05 | Container image/supply chain/runtime hardening rõ | ĐẠT | image + SBOM/provenance |
| G7-06 | Config/secrets lifecycle/rotation/break-glass rõ | ĐẠT | config/secrets + security |
| G7-07 | CI/CD/impact/test/release/promotion/rollback rõ | ĐẠT | CI/CD artifacts, 16 pipeline rows |
| G7-08 | Infra/service/pipeline/data/lineage/security observability rõ | ĐẠT | observability architecture |
| G7-09 | 10 SLO definitions giữ đúng proposed/confirmed status | ĐẠT | `slo-catalog.yaml` |
| G7-10 | Alert catalog/actionability/routing/on-call/noise control rõ | ĐẠT | alert catalog/routing |
| G7-11 | Structured logging/redaction/correlation/retention rõ | ĐẠT | logging standard |
| G7-12 | Incident lifecycle/contain/recover/PIR rõ | ĐẠT | incident runbook |
| G7-13 | Backup inventory/consistency/security/verification rõ | ĐẠT CÓ ĐIỀU KIỆN | schedules/retention/environment authority mở |
| G7-14 | Restore/replay/dependency order/reconciliation rõ | ĐẠT | restore runbook |
| G7-15 | DR tiers/failure domains/16 scenarios/RPO-RTO rõ | ĐẠT CÓ ĐIỀU KIỆN | targets chưa proven |
| G7-16 | Capacity/performance/cost/scaling triggers rõ | ĐẠT CÓ ĐIỀU KIỆN | provider/budget/production concurrency mở |
| G7-17 | Maintenance cho 15 component classes rõ | ĐẠT | housekeeping |
| G7-18 | 20 service operations records có owner/recovery/capacity | ĐẠT | service matrix |
| G7-19 | 46 traceability controls bao phủ NFR/risk/gates | ĐẠT | traceability CSV |
| G7-20 | Synthetic-only/greenfield/no secret/no overclaim giữ nguyên | ĐẠT | policies + QA |
| G7-21 | Chủ dự án duyệt D7-001–D7-018 | ĐẠT | `CONFIRM PHASE 7`, ngày 16/07/2026 |

## 2. Quyết định cần phê duyệt

| ID | Quyết định | Trade-off/ảnh hưởng |
|---|---|---|
| D7-001 | Phân biệt Designed/Implemented/Proven; G7 chỉ đạt Designed | Hạn chế portfolio claim sớm; tăng tính trung thực |
| D7-002 | Bốn environment logic; production-reference chưa có provider | Không có prod demo giả; IaC chờ authority |
| D7-003 | Docker Compose chỉ local integration, không HA/production | Đơn giản/portable; không chứng minh availability |
| D7-004 | Profile-based core/CDC/BI/observability/governance/scale | Ít resource/toil; cần profile test matrix |
| D7-005 | Build once/promote same digest + release manifest/SBOM/provenance | Supply-chain rõ; thêm artifact management |
| D7-006 | Config typed/externalized; secret per workload, no shared admin/fallback | Setup phức tạp hơn; giảm leakage/blast radius |
| D7-007 | CI fast PR + selective/nightly/release/game-day; impact graph không skip downstream contract | Tối ưu thời gian nhưng vẫn bảo vệ critical paths |
| D7-008 | Test pyramid gồm failure/recovery/security/reconciliation, không chỉ unit/integration | Tăng effort; mới chứng minh production-like behavior |
| D7-009 | Release rollback tách code/config/schema/data/metric/restore-replay | Runbook phức tạp hơn; tránh rollback giả an toàn |
| D7-010 | Prometheus/Grafana + structured stdout baseline; Loki deferred | Search log hạn chế; ít stateful service/toil |
| D7-011 | SLI đo decision outcome/end-to-end; không container/DAG-only | Instrument khó hơn; số đo có ý nghĩa business |
| D7-012 | Alert phải có severity/impact/owner/runbook/dedup/recovery; solo mode không giả 24x7 | Trung thực staffing; production on-call vẫn gap |
| D7-013 | LKG atomic publish; failed build không overwrite; security breach không serve LKG | Có staleness nhưng tránh dữ liệu sai |
| D7-014 | Backup là independent verified copy; Kafka buffer rebuild từ source/raw; table backup cùng DB bị loại | Recovery đúng hơn; cần nhiều loại backup/drill |
| D7-015 | Restore/DR thành công chỉ khi data/security/consumer reconcile, không chỉ service up | Drill lâu hơn; chứng minh outcome thực |
| D7-016 | RPO/RTO/freshness/availability giữ proposed tới khi repeated drill/measurement đạt | Chưa được claim production-ready; không bịa evidence |
| D7-017 | Scale theo evidence: optimize→isolate→vertical→distributed; Spark/K8s/cloud theo trigger | Tránh overengineering; có thể nâng cấp muộn hơn |
| D7-018 | Stateful maintenance/upgrade có backup/compatibility/rollback và không nâng nhiều component lớn cùng lúc | Release chậm hơn; giảm correlated failure |

## 3. Open items không được G7 hợp thức hóa

| Gap | Consequence |
|---|---|
| Production provider/network/IAM/IaC | Không deploy/claim production topology/HA |
| Hardware/cloud/license budget | Không chốt sizing/dollar cost/Power BI activation |
| Production concurrency/users | Không chốt Trino/Superset/Power BI capacity |
| Retention/legal basis | Không chốt backup/log/audit/data retention schedules |
| Owner-approved SLO/on-call staffing | Không claim 24x7 response/error budget operation |
| Source retention/authority | OP-1 RPO/replay có thể không đạt nếu outage vượt binlog/API window |
| Runtime POC versions | Không pin digest/version matrix hoặc claim compatibility proven |

## 4. Definition of Done Phase 7

- [x] Environment, Compose, image, config, secret và network contracts đầy đủ.
- [x] CI/CD, 16 pipeline definitions, test pyramid, release/rollback/provenance đầy đủ.
- [x] Six-layer observability, 10 SLOs, alert catalog, logging/routing/incident đầy đủ.
- [x] Backup strategy, 15 backup inventory records, restore/replay và DR strategy đầy đủ.
- [x] 16 DR scenarios, capacity/performance/cost và maintenance controls đầy đủ.
- [x] 20 service operations records và DataOps RACI đầy đủ.
- [x] 46 traceability controls bao phủ approved NFR, risk và prior gates.
- [x] Không overclaim Compose/HA/production/security/recovery/performance.
- [x] Synthetic-only và greenfield boundary được giữ.
- [x] Chủ dự án phê duyệt D7-001–D7-018 ngày 16/07/2026.

## 5. Residual risks

| Risk | Mức | Mitigation/next work |
|---|---|---|
| Nhiều stateful service vượt laptop/solo toil | High | profiles, resource limits, optional off, measured toil |
| RPO 15m khó đạt với local/single-node/source retention | Critical | source/binlog/raw strategy, test-reference drill, rebaseline owner |
| Iceberg catalog-object restore phức tạp | High | consistent checkpoints, restore pilot, no manual delete |
| Kafka/Connect upgrade/recovery duplicates/gaps | High | offsets/history backup strategy, idempotent sink, replay tests |
| Shared local PostgreSQL failure domain | High | logical isolation + separate backups; production-reference physical separation |
| Alert/noise không có real workload evidence | Medium | failure injection/actionability metrics, tune after runtime |
| Supply-chain signing/IaC capabilities chưa chọn | Medium/High | checksum/SBOM baseline; provider ADR and provenance implementation |
| Một người không thể trực 24x7/separate all duties | High | no fake claim; role-hat evidence, external review, staffing gap |

## 6. QA đã thực hiện

- Parse `slo-catalog.yaml`, `alert-catalog.yaml`, `backup-inventory.yaml` và kiểm tra unique IDs.
- Parse 4 CSV; kiểm tra số row/cột và duplicate trace/scenario/pipeline/service IDs.
- Kiểm tra toàn bộ links/encoding và D7-001–D7-018 coverage.
- Đối chiếu 10 SLO, alert catalog, 15 backup records, 16 DR scenarios, 20 service records, 46 trace controls.
- Đối chiếu với NFR catalog, G3 component choices, G4 task/Compose contract, G5 replay/model, G6 governance/access/DQ.
- Quét ranh giới: không có secret value, real row, dataset import, HA/production claim thiếu evidence.

## 7. Biên bản phê duyệt

- Chủ dự án đã phản hồi `CONFIRM PHASE 7` ngày 16/07/2026.
- D7-001–D7-018 trở thành DataOps design baseline cho các phase sau.
- `Designed` không tự chuyển thành `Implemented` hoặc `Proven`; runtime evidence vẫn là điều kiện release claim.
- Production provider, retention, concurrency, budget và on-call staffing gaps tiếp tục mở.

## 8. Điểm chuyển phase

G7 đã đóng. Phase 8 được phép bắt đầu; chưa được tuyên bố DataOps controls đã implemented/proven nếu chưa có implementation evidence.
