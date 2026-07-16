# Mô hình chi phí và operational toil

## 1. Boundary

Budget cloud, hardware và Power BI license đang `unknown`; vì vậy tài liệu không bịa số tiền. Cost được đánh giá theo driver, scenario và service-hour. Giá thực tế chỉ được chốt khi region/license/hardware được cung cấp.

## 2. Cost drivers

| Driver | Công thức khái niệm | Control |
|---|---|---|
| Compute | service replicas × CPU/RAM × runtime hours | Compose profiles; stop optional service |
| Object storage | data + Iceberg snapshots + delete files + replication | retention, compaction, expiry, tiering |
| Kafka | ingress × retention × replication + internal topics | selective topics, bounded retention |
| Query | scanned bytes × concurrency/complexity | partition pruning, aggregates, cache only if measured |
| BI | users/capacity/gateway/refresh | Superset baseline, Power BI optional license ADR |
| Ops labor | bootstrap + patch + backup + restore + incident + upgrade | toil log, runbook, automation |
| Risk | unpatched/unsupported/license obligations | SBOM, source register, exit strategy |

## 3. Service footprint

| Profile | Stateful services chính | Toil risk |
|---|---:|---|
| PostgreSQL-centered fallback | 3–4 | Low |
| Selective lakehouse `core` | 6–8 | Medium |
| `core+cdc` | 9–12 | Medium/High |
| Full proposed always-on | 16+ | Very High; không phù hợp solo |

Số service là chỉ báo complexity, không phải score tuyệt đối. Shared PostgreSQL local giảm process nhưng không loại backup/migration responsibility của từng workload.

## 4. Toil budget

| Hoạt động | Budget steady-state đề xuất |
|---|---:|
| Health/alert review | ≤30 phút/tuần |
| Dependency/image/security update | ≤2 giờ/tháng |
| Backup verification/restore drill amortized | ≤2 giờ/tháng |
| Iceberg maintenance tuning | ≤1 giờ/tháng sau ổn định |
| Kafka/Connect/registry operation | ≤4 giờ/tháng sau ổn định |
| Toàn core platform | ≤8 giờ/tháng steady-state, không tính feature build |

NFR tổng vẫn là 15–20 giờ/tuần cho toàn project; toil không được ăn phần lớn capacity build/analytics.

## 5. Scenario

| Scenario | Storage | Runtime | BI | Quyết định |
|---|---|---|---|---|
| Portfolio laptop | SeaweedFS single-node | Compose profiles, tắt khi không dùng | Superset; PBI Desktop optional | Baseline |
| CI | Ephemeral small fixtures | Jobs tuần tự/cache image | Không full BI | Contract/smoke only |
| Low-cost cloud demo | Managed object store + small compute | Scheduled/auto-stop | Superset limited | Chỉ khi budget rõ |
| Production-reference | Managed/HA services | Sizing theo SLO/concurrency | License/capacity | Design only, không cost claim |

## 6. MinIO total-risk disposition

MinIO có thể từng là lựa chọn local quen thuộc, nhưng tại 16/07/2026 repository chính đã archive, community distribution source-only và support best-effort. Chi phí ẩn gồm tự build, tự chịu patch/security và AGPL review. Vì VDP là greenfield, không có migration sunk cost; quyết định kinh tế là không chọn MinIO baseline.

## 7. Scale/cost gates

- Không tăng Kafka partition/replica trước measured throughput/recovery need.
- Không thêm Trino worker trước query/resource evidence.
- Không bật Spark cluster trước trigger ADR-005.
- Không bật OpenMetadata/Loki/Cube chỉ vì service có dashboard đẹp.
- Mỗi optional component phải chứng minh value > monthly toil + backup/upgrade cost.
