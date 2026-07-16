# Kế hoạch POC và benchmark Phase 3/4

**Status:** Proposed; execution bị khóa đến khi G3 được duyệt.  
**Nguyên tắc:** Chỉ synthetic data; cùng seed/scenario cho mọi candidate; lưu hardware/image/config/query/result; thất bại cũng là evidence.

## 1. POC register

| ID | POC | NFR/decision | Profile | Kết quả cần có |
|---|---|---|---|---|
| POC-01 | Clean bootstrap và source | REP/CAP/SEC | `core` | MySQL→L0 batch→mart dựng được từ clean machine |
| POC-02 | CDC correctness | FRE/COR/TIM | `cdc` | Snapshot + I/U/D/tombstone/restart/replay đúng |
| POC-03 | Registry + Iceberg sink | COR/SCL | `cdc` | Compatibility, commit, schema change, small-file behavior |
| POC-04 | Storage/catalog interoperability | SCL/SEC/RCV | `core` | SeaweedFS/Lakekeeper/Trino/Iceberg operations và restore |
| POC-05 | Trino/dbt scale | SCL/CON/MNT | `scale-test` | 1M/10M/100M curve, MERGE, backfill, maintenance |
| POC-06 | Airflow orchestration/recovery | FRE/RCV/MNT | `core` | data interval, retry, backfill, atomic publish/last-known-good |
| POC-07 | DQ/metadata optional value | DQ/OBS/CAP | `quality` | dbt baseline so với Soda/OpenMetadata incremental value/toil |
| POC-08 | Superset/Power BI parity | BI/PRI/CON | `bi` | metric, RLS/CLS, freshness, drill parity |
| POC-09 | Observability/failure injection | OBS/AVL/RCV | `observability` | alert owner/runbook và MTTD/MTTR evidence |
| POC-10 | dlt fit | COR/MNT | isolated | State/replay/schema transparency và code reduction |

## 2. Synthetic scenarios bắt buộc

1. Valid baseline với stable seed, PK/FK và lifecycle.
2. Booking created → confirmed → rescheduled → checked-in → completed.
3. Booking cancelled/no-show sau khi record đã land.
4. Sale/payment insert, update, refund/delete/tombstone.
5. Duplicate/retry/out-of-order/late 1 giờ và late 3 ngày.
6. Connector stop/restart trước và sau offset commit.
7. Additive field, incompatible rename/type change và schema registry rejection.
8. Catalog/object store/Trino outage, partial batch và DQ failure.
9. PII-like access negative tests cho persona không được phép.
10. Identical seed run twice phải cho control hashes giống nhau.

## 3. Acceptance chi tiết

### POC-01 — Clean bootstrap

- Một command/documented task dựng profile; không manual edit container.
- Không dùng tag `latest`, không secret trong Git/log/image.
- Không process nào mở/read path `VDP_Base/dataset`.
- Small fixture source→mart hoàn tất; teardown không xóa data trừ explicit reset.
- Thời gian bootstrap và peak resource được ghi, không đặt ngưỡng giả khi hardware chưa khai báo.

### POC-02 — CDC correctness

- 100% expected logical keys và operations reconcile với source mutation ledger.
- Count/key tolerance bằng 0; monetary tolerance theo rounding policy.
- Restart/replay không tạo logical duplicate hoặc mất delete.
- `source_event_time`, `ingested_at`, `landed_at`, source position và schema version hiện diện.
- OP-1 end-to-end P95 ≤15 phút trên profile đã khai báo; báo cáo tách processing và queue lag.

### POC-03 — Registry/sink

- Backward-compatible field addition pass; breaking change bị chặn/quarantine.
- Sink restart giữ commit correctness.
- Commit interval đáp ứng freshness nhưng file-count/size không vượt maintenance budget.
- Control/DLQ topics không chứa secret; restricted fields không leak qua failed sample/log.

### POC-04 — Object/catalog

- Test bucket create/list/put/get/delete, multipart, conditional behavior, checksum và path-style access cần thiết.
- Trino create/insert/merge/delete/time-travel/optimize/expire snapshot trên Iceberg v2 pass.
- Lakekeeper DB backup + object snapshot/backup restore thành table queryable và reconcile.
- Catalog auth/technical identity test; BI không có direct object credential.
- Nếu một S3 operation critical fail, SeaweedFS không được accepted chỉ vì basic put/get pass.

### POC-05 — Scale

| Profile | Data | Required report |
|---|---:|---|
| Small | 1M fact rows | correctness + baseline latency/resource |
| Medium | 10M | scaling curve, partition pruning, file statistics |
| Large | 100M | nếu hardware đủ: batch/MERGE/BI concurrency/maintenance; nếu không: giới hạn được ghi |
| Design | 1B | sizing/partition/file-count/scale-out evidence; không claim runtime benchmark |

Không đặt latency pass giả cho 100M khi hardware unknown. Pass dựa trên: không OOM/corrupt, correctness 100%, monotonic resource report, query plan/pruning đúng, maintenance bounded và có capacity projection. Sau khi inventory hardware có, G4 bổ sung time threshold.

### POC-06 — Airflow

- Rerun cùng data interval tạo cùng business outcome.
- Bounded backfill không dùng `now()` để quyết định data range.
- Failure trước publish giữ last-known-good mart.
- Pool/concurrency ngăn source/query overload; timeout/retry có upper bound.
- DAG parse không gọi DB/API; business SQL nằm trong dbt/model package.

### POC-07 — Optional governance tools

Baseline dbt/Python/OpenLineage được đo trước. Soda/OpenMetadata chỉ pass adoption nếu:

- tạo control/discovery capability chưa có;
- không duplicate >30% definitions;
- incremental steady-state toil ≤2 giờ/tháng/tool;
- backup/upgrade/resource documented;
- no PII row sample/secret leakage.

### POC-08 — BI parity

- Cùng fixture/filter/timezone/currency cho kết quả KPI giống nhau.
- RLS/CLS negative tests pass cho Finance, HR, Operations và Executive personas.
- Drill-through đạt declared grain; không expose raw restricted fields.
- Superset baseline reproducible từ source-controlled artifacts.
- Power BI license/gateway/import-vs-DirectQuery limitation được ghi; không cần Power BI để core demo pass.

### POC-09 — Failure injection

Inject connector stop, Kafka unavailable, object store unavailable, catalog unavailable, bad schema, DQ fail và Trino query timeout. Alert phải nêu data product/impact/owner/runbook; đo detection, acknowledgement, recovery và reconciliation.

### POC-10 — dlt

So sánh cùng một Pancake-like paginated source. dlt chỉ pass nếu giảm ≥30% maintained code, checkpoint export/restore được, retry không mất/nhân record, raw envelope/provenance giữ nguyên và dependency/license/security được chấp nhận.

## 4. Stop/go rules

| Tình huống | Hành động |
|---|---|
| Correctness fail | Stop; không tối ưu performance trước khi sửa |
| Synthetic boundary fail | Stop toàn bộ POC, quarantine artifact và điều tra |
| Security negative test fail | Không publish BI/metadata; tạo blocker |
| Resource vượt máy | Thu nhỏ profile; ghi limit; không suy diễn benchmark |
| Optional tool không vượt baseline | Không adopt |
| Kafka stable toil >4h/tháng | Mở ADR Debezium Server/incremental alternative |
| Core stable toil >8h/tháng | Giảm services trước khi thêm domain |

## 5. Evidence bundle

Mỗi POC lưu: objective, commit SHA, image digest/version, hardware/OS, config redacted, seed/scale, start/end time, test report, query plan, metrics export, control totals, failure timeline, cost/toil, known limitations và go/no-go decision. Không lưu row dump hoặc screenshot chứa identifier.
