# Partition, Retention và Hiệu năng

## 1. Nguyên tắc

Partition theo pattern query và data maintenance, không theo mọi dimension. Iceberg hidden partition giúp evolution; partition spec có thể đổi theo thời gian. Không partition theo customer/booking/order vì cardinality cao và small-file explosion.

## 2. Baseline partition đề xuất

| Asset class | Partition ban đầu | Sort/clustering gợi ý | Ghi chú |
|---|---|---|---|
| Raw CDC lớn | `days(source_event_at)` + source object khi tách table | record key, event time | Kafka partition/offset vẫn là metadata |
| Booking/lead/check-in event | `months(event_at)` hoặc `days` nếu volume chứng minh | enterprise/source key, event time | Chọn sau volume POC |
| Sale/payment/inventory movement | `months(primary_business_time)` | branch/item/customer key + time theo query | Không partition currency/status |
| Daily source/snapshot fact | `months(snapshot_or_spend_date)` | common dimension keys | Không cộng across snapshots |
| Dimension nhỏ/vừa | không partition | business/source key | SCD lớn có thể bucket/partition sau benchmark |
| Identity evidence | controlled partition theo source/time | token/key | Restricted, ưu tiên access isolation |

## 3. File management

- Target file size khởi điểm 256–512 MiB chỉ là POC hypothesis, phải đo trên laptop/Trino/object store.
- Streaming micro-batch không publish hàng nghìn file nhỏ; chạy compaction theo file-count/size trigger.
- Expire snapshot/orphan file theo retention và recovery window; không chạy maintenance đồng thời với critical write nếu catalog/engine chưa chứng minh isolation.
- Monitor files/partition, median file size, delete files, manifest count, planning latency và scan bytes.

## 4. Incremental materialization

- Event/transaction: incremental merge/append theo unique event/version.
- SCD: merge effective rows có bounded recompute theo impacted keys.
- Snapshot: rebuild impacted date partitions từ ledger, không refresh toàn history.
- Aggregate: incremental từ changed partitions; full refresh chỉ recovery test.
- View/ephemeral khi nhỏ/reuse thấp; table khi repeated heavy join/BI SLO chứng minh.

## 5. Retention — chưa phải quyết định pháp lý

MAP-024 và legal basis còn mở. Phase 5 chỉ định nghĩa class để Phase 6 chốt:

| Class | Ví dụ | Working hypothesis | Điều kiện quyết định |
|---|---|---|---|
| Stream buffer | Kafka CDC | ngày/tuần đủ replay operational | outage/backfill SLO + disk budget |
| Raw operational | CDC/API envelope | 90–365 ngày hoặc theo audit need | privacy/legal/RPO/cost |
| Finance ledger | payment/receivable/settlement | dài hạn theo luật/chính sách | Finance/Legal |
| Analytical facts | signed events | theo reporting/portfolio need | owner + storage cost |
| PII evidence | phone/email/FaceID evidence | tối thiểu cần thiết | consent/legal/right-to-delete |
| Generated BI/cache | extract/cache | ngắn, rebuildable | tool SLO |

Không ghi “7 năm” như fact nếu chưa có jurisdiction/policy. Retention phải gồm raw, snapshots, logs, backups, exports và deletion propagation.

## 6. Query performance SLO design

Chưa có NFR production nên không cam kết giây tuyệt đối. Mỗi mart POC đo cold/warm latency p50/p95, scanned bytes, concurrency, refresh duration, file count và cost. Superset direct query là baseline; Power BI có thể Import/DirectQuery tùy use case nhưng phải giữ semantic parity và refresh lineage.

## 7. Optimization order

Đúng grain/filter → partition pruning → column pruning → statistics → compaction/sort → safe aggregate → cache/BI import. Không tạo OBT/pivot trước khi profiler chỉ ra bottleneck và có parity/rebuild test.

