# ADR-004 — Object storage, table format và catalog

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** Data Architect / DataOps
- **Review:** Sau POC-03/04 và security/license review

## Context

VDP cần storage-compute separation, atomic publication, replay, schema evolution và design ceiling 1B rows. Đề xuất cũ dùng MinIO nhưng tình trạng dự án đã thay đổi.

## Options

- PostgreSQL analytical store.
- SeaweedFS S3 + Iceberg v2 + Lakekeeper REST.
- MinIO + Iceberg.
- Managed S3/object storage + managed/REST catalog.

## Decision

Local baseline chọn SeaweedFS S3 endpoint, Apache Iceberg v2/Parquet và Lakekeeper Iceberg REST Catalog. Production-reference ưu tiên managed S3/Blob/GCS khi environment/budget có. MinIO bị loại: repository chính thức archive 25/04/2026, source-only và support best-effort.

## Rationale

S3 API + Iceberg REST giữ portability. Iceberg v2 hỗ trợ row-level DML và mature multi-engine path; v3 chưa vào baseline. Lakekeeper cung cấp REST/catalog/auth boundary có thể thay thế bằng Polaris/Nessie/managed catalog.

## Consequences

- Bắt buộc vận hành snapshot expiry, orphan cleanup, compaction, manifest/statistics và catalog backup.
- Không được xóa file Iceberg trực tiếp.
- SeaweedFS phải qua S3 conditional/multipart/list/delete/checksum POC; “S3-compatible” không tự động là pass.

## Reversal

Nếu POC fail, đổi object endpoint mà không đổi table contract. Nếu catalog fail maturity/security, đổi REST implementation. PostgreSQL-centered fallback được phép cho MVP nhưng không được claim lakehouse scale ceiling.
