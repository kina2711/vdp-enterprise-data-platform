# CDC, Incremental, Late Data và Replay

## 1. Ba ingestion modes

| Mode | Khi dùng | Watermark/idempotency | Delete semantics |
|---|---|---|---|
| CDC Debezium | MySQL table có PK/binlog và change volume phù hợp | topic-partition-offset + source LSN/binlog position | tombstone/delete event |
| Incremental query | Source không CDC nhưng có stable updated key | `(updated_at, tie_breaker_pk)` high-water mark + overlap | source soft-delete hoặc periodic anti-join có kiểm soát |
| API/file batch | Pancake/Ads/ERP export | cursor/page/file checksum + extraction window | contract-specific disappearance không tự coi delete |

CDC áp dụng chọn lọc, không phải mọi bảng. Reference/manual master nhỏ có thể snapshot/versioned ingest; Ads aggregate dùng API incremental revision.

## 2. Event metadata chuẩn

Mọi standardized record có: `source_event_at`, `source_commit_at` nếu có, `ingested_at`, `processed_at`, `source_operation`, `source_version`, `source_offset`, `record_key`, `record_hash`, `is_deleted`, `ingestion_run_id`, `contract_version`.

## 3. Idempotency và deduplication

- Raw uniqueness theo source stream locator, không theo payload time.
- Staging chọn bản source version cuối cùng theo offset/version, nhưng giữ duplicate audit count.
- Core event ID deterministic; MERGE chỉ thay đúng version/current projection.
- Kafka delivery at-least-once được chấp nhận; exactly-once end-to-end không được tuyên bố nếu sink/replay chưa chứng minh.
- Out-of-order event được sắp theo source sequence trước event time nếu sequence có thẩm quyền.

## 4. Late-arrival classes

| Class | Ví dụ | Xử lý |
|---|---|---|
| Late dimension | employee/customer/product đến sau fact | gắn `NOT_YET_KNOWN`; re-key khi dimension đến; audit unknown aging |
| Late event trong window | booking cũ bị cancel, return đến sau sale | upsert/version core, restate affected mart/snapshot |
| Late event ngoài window | cost adjustment kỳ đã đóng | exception + owner/Finance approval trước restatement |
| Source correction | update amount/status | preserve previous version; new effective/recorded state |
| Hard delete | source delete | raw tombstone; close SCD/current; fact reversal/delete policy theo contract |

Correction window không hard-code “7 ngày” vì tên legacy. Window theo source SLA, maximum observed lateness và business close policy sau POC.

## 5. Booking-specific rule

Query “created today, excluding cancelled” bị loại. Booking ingestion phải capture thay đổi của mọi booking qua CDC hoặc `updated_at+PK` watermark; cancellation là event. Accumulating fact được rebuild từ lifecycle event, nên booking cũ cancel hôm nay không biến mất khỏi audit.

## 6. Refund và return

Return là transaction mới. Matching ưu tiên explicit original-line key; tiếp theo governed document mapping; heuristic chỉ tạo candidate và exception, không tự ghép nếu có ambiguity. First purchase/retention dùng valid net economic event theo policy, không dùng `MIN(order_date)` bất chấp refund.

## 7. Replay/backfill protocol

1. Định nghĩa source range/offset và target partitions.
2. Chụp control totals trước replay.
3. Chạy vào isolated run/version hoặc branch table.
4. Validate schema, count, distinct keys, signed amounts, identity unknown và reconciliation.
5. Atomic publish/merge.
6. Recompute impacted snapshots/semantic cache.
7. Ghi replay ledger: reason, actor, range, code/contract version, before/after delta.

Replay phải deterministic theo `as_of_at`; không dùng wall clock trong business SQL.

## 8. Schema evolution

Add nullable/optional field có compatibility test. Rename/type narrowing/key/change semantics là breaking; cần contract version, dual-read/write hoặc backfill và consumer approval. Unknown field trong raw vẫn giữ payload; staging không âm thầm `SELECT *`.

## 9. Tests tối thiểu

Duplicate delivery, out-of-order, old booking cancellation, late dimension, update cùng timestamp khác PK, tombstone, schema add/break, refund sau kỳ, replay hai lần, partial API page, file duplicate, source reset và snapshot restatement.

