# ADR-001 — Cơ sở dữ liệu nguồn và control metadata

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** Principal Data Architect / DataOps
- **Review:** Sau POC-01 hoặc khi đổi source simulation scope

## Context

VDP cần một OLTP synthetic có transaction/binlog để mô phỏng CDC. Airflow, Superset và Iceberg REST catalog cần relational metadata nhưng không được trộn với analytical facts.

## Options

1. MySQL cho OLTP và PostgreSQL cho control metadata.
2. PostgreSQL cho tất cả.
3. MySQL cho cả OLTP và control metadata.

## Decision

Chọn MySQL làm synthetic OLTP; chọn PostgreSQL làm control/metadata engine. Mỗi application dùng logical database/schema và identity riêng. Không dùng PostgreSQL control DB làm DWH.

## Rationale

MySQL đáp ứng assumption A-003 và Debezium binlog learning. PostgreSQL có ecosystem tốt cho Airflow/Superset/Lakekeeper metadata. Việc tách role ngăn analytical workload tác động control plane.

## Trade-off và consequence

- Tích cực: source simulation đúng mục tiêu CDC, control DB phổ biến, backup boundary rõ.
- Tiêu cực: phải pin/vá/vận hành hai DB engine; local PostgreSQL vẫn là shared failure domain.
- Security: dedicated users, no shared admin, TLS production-reference, secrets externalized.
- Recovery: backup/migration độc lập; DEV source có thể regenerate nhưng control evidence không mặc định bị bỏ.

## Reversal

Đổi synthetic source sang PostgreSQL chỉ bằng ADR mới và phải viết lại CDC connector/scenario. Control metadata có thể chuyển managed PostgreSQL mà không đổi data product contract.
