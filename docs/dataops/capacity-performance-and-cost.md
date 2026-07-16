# Capacity, Performance và Cost Management

## 1. Capacity không dựa vào cảm giác

Theo dõi resource demand, saturation, retained state, growth rate và headroom cho từng service. Mỗi benchmark ghi hardware/OS/container runtime, service/image/config, data scenario/seed/scale, concurrency, cold/warm, correctness result.

## 2. Baseline profiles

| Profile | Fact rows | Mục tiêu | Claim boundary |
|---|---:|---|---|
| `tiny` | hàng nghìn | CI/unit/integration | correctness only |
| `small` | 1 triệu | local POC/end-to-end | measured on recorded hardware |
| `medium` | 10 triệu | query/compaction/concurrency | dedicated test when feasible |
| `large` | 100 triệu | scale curve/partition/file planning | manual/resource gated |
| design ceiling | 1 tỷ | logical contract/scale-out review | không laptop benchmark claim |

## 3. Service capacity signals

| Component | Primary limit | Signals/actions |
|---|---|---|
| MySQL | disk/binlog/connections/write rate | binlog headroom, slow query, backup duration |
| PostgreSQL | disk/WAL/connections/vacuum | DB size, bloat, lock, backup/restore time |
| Kafka | disk/partition/throughput/lag | retention headroom, partition skew, consumer catch-up |
| Connect | tasks/CPU/heap/source/sink rate | lag, error/retry, commit batch |
| SeaweedFS | capacity/IO/list latency | free space, object count, errors |
| Lakekeeper | DB/commit/catalog load | request latency/error, metadata growth |
| Iceberg | file/manifest/delete file/snapshot count | compaction, expiry, planning/commit latency |
| Trino | coordinator memory/query queue/spill/scan | p95, queued, failure, scanned bytes, workload groups |
| Airflow | scheduler parse/task concurrency/DB | heartbeat, queue, duration, zombie |
| Superset | web/worker/DB/cache/query concurrency | request/query/refresh latency and errors |
| Prometheus/Grafana | series/cardinality/storage | scrape samples, TSDB growth, query latency |

## 4. Performance acceptance

- NFR local: ≥5 concurrent BI queries without ingestion/reconciliation failure; latency target determined by use case/benchmark.
- OP-1 freshness includes CDC commit/batch/model/reconcile/publish.
- Query tests cover common dashboard filters/drill and worst reasonable period.
- Correctness/reconciliation must pass under load; fast wrong result fails.
- Recovery/backfill throughput measured separately from steady state.

## 5. Scaling order

Fix grain/query/partition pruning → statistics/file compaction/sort → workload isolation/concurrency limits → vertical resources → additional workers/partitions → managed/distributed topology. Do not add Spark/Kubernetes before measured bottleneck and owner capacity.

## 6. Resource budget

Compose overlays define conservative CPU/memory limits and JVM heaps after POC. Start profiles separately; cdc + observability + BI not always-on. Disk reserve covers data + compaction/rewrite + backup temporary space. Alert based on forecasted exhaustion, not only 100% disk.

## 7. Cost model

Track hardware/storage, cloud object/compute/network if used, CI minutes/artifact storage, Power BI/license/gateway, backup target, operator toil and opportunity cost. Unknown budget stays gap `NFR-CST-001`; no fake dollar estimate without provider/usage.

## 8. Cost allocation/showback

Tag environment/profile/domain/workload/release. Attribute storage by bucket/table, Trino scanned bytes/query class, CI by workflow, optional services by profile, operator toil by category. Shared platform cost can be shown separately; no arbitrary chargeback without business model.

## 9. Scaling/optional triggers

- Airflow distributed executor when local concurrency/isolation repeatedly fails.
- Spark when dbt/Trino batch exceeds SLO at justified scale.
- Loki when log search materially reduces MTTR.
- OpenMetadata when discovery/impact bottleneck measured.
- Power BI when enterprise showcase/license/use case justifies.
- Cloud/K8s when availability/concurrency/operating environment requires.

## 10. Capacity review output

Current vs forecast, headroom/exhaustion date, bottleneck evidence, options, correctness/security impact, cost/toil, decision/owner/date and re-test plan.

