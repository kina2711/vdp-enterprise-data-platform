# Cổng chất lượng Phase 3 — Technology Evaluation

**Mã cổng:** G3  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** `ĐẠT — ĐÃ ĐƯỢC CHỦ DỰ ÁN PHÊ DUYỆT`  
**Ngày phê duyệt:** 16/07/2026  
**Điều kiện sang Phase 4:** Đã thỏa mãn. Chủ dự án xác nhận `CONFIRM PHASE 3`, chấp nhận D3-001–D3-012 và cho phép thiết kế/scaffold repository theo quality gate tiếp theo.

## 1. Gate checklist

| ID | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| G3-01 | G2 được phê duyệt | ĐẠT | `docs/architecture/phase-2-quality-gate.md` |
| G3-02 | Có simplest/proposed/credible alternative | ĐẠT | `decision-matrix.md` |
| G3-03 | Chấm business/NFR/correctness/toil/cost/exit | ĐẠT | Weighted matrix và sensitivity |
| G3-04 | Từng component có role/trade-off/alternative/best practice | ĐẠT | `component-catalog.md` |
| G3-05 | Có ADR context/options/decision/consequence/reversal | ĐẠT | ADR-001–ADR-010 |
| G3-06 | Full stack được phản biện, không mặc định chấp nhận | ĐẠT | Option C bị loại baseline |
| G3-07 | MinIO lifecycle/license/support được đánh giá theo hiện trạng | ĐẠT | ADR-004 và official source register |
| G3-08 | CDC selective, không streaming hóa mọi source | ĐẠT | ADR-003/006 |
| G3-09 | Spark/Cube/OpenMetadata/Soda/Loki có trigger | ĐẠT | Component catalog/ADRs |
| G3-10 | Superset baseline và Power BI optional có parity gate | ĐẠT | ADR-008/POC-08 |
| G3-11 | Local Compose không bị gọi là production HA | ĐẠT | ADR-010/environment profiles |
| G3-12 | Unknown budget/concurrency/retention không bị che | ĐẠT | Matrix, cost model, traceability |
| G3-13 | Có POC correctness/scale/security/recovery/toil | ĐẠT | `poc-acceptance-plan.md` |
| G3-14 | Có traceability requirement→decision→test | ĐẠT | 29 trace rows |
| G3-15 | Greenfield/synthetic-only boundary được giữ | ĐẠT | README, ADR, POC controls |
| G3-16 | Chủ dự án phê duyệt quyết định | ĐẠT | Xác nhận `CONFIRM PHASE 3` ngày 16/07/2026 |

## 2. Quyết định cần phê duyệt

| ID | Decision | Tác động |
|---|---|---|
| D3-001 | Chọn Selective Open Lakehouse thay PostgreSQL-only/full stack | Giữ lakehouse/CDC learning nhưng giới hạn service footprint |
| D3-002 | MySQL synthetic OLTP + PostgreSQL control metadata | Hai DB engine, role tách rõ |
| D3-003 | Apache Airflow 3.x, LocalExecutor local; không port DAG cũ | Phase 4 scaffold theo thin-DAG contract |
| D3-004 | Selective Debezium + Kafka KRaft + Kafka Connect + Apicurio | Chỉ bật profile `cdc`; cần correctness/toil POC |
| D3-005 | Apache Iceberg Sink Connector cho Kafka→L0 | Commit/small-file/schema POC bắt buộc |
| D3-006 | Không dùng MinIO; POC SeaweedFS S3 local; giữ cloud S3 exit | Phản ánh MinIO archive ngày 25/04/2026 |
| D3-007 | Iceberg v2/Parquet + Lakekeeper REST Catalog | Multi-engine/storage separation; maintenance/catalog backup bắt buộc |
| D3-008 | Trino + dbt Core/dbt-trino; Spark optional theo trigger | Một SQL engine chính; scale POC trước Spark |
| D3-009 | Thin Python batch/API framework; dlt chỉ POC | State/completeness/replay minh bạch |
| D3-010 | dbt/Python/OpenLineage core; Soda/OpenMetadata/GX không ở baseline | Capability trước UI/tool breadth |
| D3-011 | Governed marts + Superset baseline; Power BI optional; Cube deferred | Dual-BI metric/security parity |
| D3-012 | Prometheus/Grafana core, Loki conditional; Compose local, production-neutral | Không claim HA; optional observability theo evidence |

## 3. Accepted risk nếu phê duyệt

| Risk | Mức | Acceptance boundary |
|---|---|---|
| SeaweedFS/Lakekeeper interoperability/maturity | High | Chỉ `Proposed` đến POC-04; có S3/REST exit |
| Nhiều stateful service khi bật CDC | High | Profile-gated; core/cdc toil threshold |
| Trino/dbt/Iceberg release compatibility | High | Pin matrix/digests và integration suite Phase 4 |
| Production concurrency/budget unknown | High | Không claim capacity/cost; scenario only |
| Iceberg maintenance/small files | Medium/High | POC-03/05, compaction/expiry runbook |
| Power BI licensing/gateway | Medium | Optional; Superset core không phụ thuộc |
| Optional tools bị hoãn làm portfolio ít “đủ logo” | Low | Ưu tiên evidence/correctness; có trigger để bổ sung |

## 4. Definition of Done Phase 3

- [x] Stack tối thiểu được chọn từ business/NFR.
- [x] Ít nhất ba architecture option được đánh giá.
- [x] 10 ADR có alternative, trade-off và reversal.
- [x] Từng technology người dùng yêu cầu được chọn, hoãn hoặc loại có lý do.
- [x] Luồng CDC/batch/lakehouse/dbt/BI/AI-ready xuyên suốt rõ.
- [x] Cost, license, operational toil và profile boundary rõ.
- [x] POC/benchmark/failure/security/BI parity acceptance rõ.
- [x] 29 requirement/NFR decision traces được lập.
- [x] Chủ dự án duyệt D3-001–D3-012.

## 5. Những gì phê duyệt G3 không có nghĩa

- Không có nghĩa các image/version đã tương thích hoặc được pin.
- Không có nghĩa POC đã pass.
- Không có nghĩa SeaweedFS/Lakekeeper đã được chấp nhận production.
- Không có nghĩa 100M/1B benchmark đã chạy.
- Không có nghĩa Docker Compose là production HA.
- Không cho phép dùng real dataset.

## 6. Phản hồi

- `CONFIRM PHASE 3` — chấp nhận D3-001–D3-012 và cho phép Phase 4 thiết kế/scaffold cấu trúc project theo stack, đồng thời chuẩn bị POC implementation.
- `CONDITIONAL CONFIRM PHASE 3: ...` — chấp nhận có điều kiện.
- Hoặc nêu ID quyết định/file cần chỉnh; Phase 3 tiếp tục mở.

## 7. Điểm dừng

Điểm dừng G3 đã được giải phóng ngày 16/07/2026. Phase 4 được phép thiết kế repository contract; việc triển khai service và chạy POC vẫn phải tuân theo scope/gate của Phase 4 và roadmap.
