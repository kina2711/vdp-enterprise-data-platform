# ADR-003 — Selective CDC và event backbone

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** Data Engineering / DataOps
- **Review:** Sau POC-02/03 và toil review 30 ngày

## Context

Booking OP-1 cần freshness ≤15 phút, capture cancel/update/delete và bounded replay. Không phải mọi table đều có nhu cầu streaming.

## Options

1. Debezium + Kafka Connect + Kafka KRaft + registry.
2. Debezium Server direct sink.
3. Updated-at polling/batch incremental.

## Decision

Chọn option 1 cho allowlist Booking/check-in/sale/payment events. Chọn Apicurio Registry và Apache Iceberg Sink Connector. Nguồn còn lại dùng batch/API incremental.

## Rationale

Kafka có giá trị thật khi có replay, nhiều consumer, delete/order và decoupling. Selective scope tránh biến mọi source thành event stream. KRaft combined mode chỉ dành cho local; production-reference tách roles/replication.

## Correctness model

Transport được coi là at-least-once. `event_id`, aggregate key, source position, transaction sequence, event/ingest/landed time và schema version tạo idempotency. Reconciliation mới là bằng chứng business outcome đúng.

## Risks

- Binlog bị purge khi outage dài.
- Restart tạo duplicate.
- Schema compatibility sai làm consumer fail.
- Small files/commit conflict ở Iceberg sink.

## Mitigation/exit

Monitor binlog headroom/lag, backup internal topics, failure injection và compact/maintenance. Nếu chỉ còn một consumer và stable toil vượt 4 giờ/tháng, đánh giá Debezium Server hoặc incremental fallback nhưng giữ envelope contract.
