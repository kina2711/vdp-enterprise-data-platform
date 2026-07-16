# ADR-006 — Batch, API và file ingestion

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** Data Engineering
- **Review:** Sau Pancake-like POC

## Decision

Xây thin Python contract-first ingestion framework cho REST/database/file. `dlt` là candidate POC, không phải dependency core. Airbyte không được chọn baseline.

## Required behavior

Cursor/keyset, checkpoint transactional, pagination completeness, retry/backoff/jitter, rate limit, manifest/checksum, immutable raw envelope, quarantine, schema contract, delete/late semantics, run audit và idempotent replay.

## Why

VDP evidence có page-first-only, OFFSET, manual Excel và dynamic targets. Framework phải làm state và completeness hiển thị rõ. Generic connector không được phép che các correctness controls này.

## dlt acceptance

Chỉ nhận nếu POC chứng minh state export/restore, bounded replay, schema contract/evolution, S3/Iceberg path, no hidden cloud dependency và giảm ít nhất 30% custom code mà không giảm testability.

## Reversal

Từng source có thể dùng dlt/Airbyte sau ADR con; raw envelope, manifest và audit contract không đổi.
