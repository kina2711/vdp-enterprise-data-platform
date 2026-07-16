# ADR-002 — Chọn Apache Airflow làm orchestrator

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** DataOps / Data Engineering
- **Review:** Sau POC-06 và M10 Booking vertical slice

## Context

38 DAG tham chiếu cho thấy knowledge continuity nhưng cũng cho thấy anti-pattern: monolith, business SQL trong Python, wall-clock và destructive load. Cần chọn orchestrator mà không tái sử dụng thiết kế cũ.

## Options

- Airflow 3.x: scheduling/backfill/data intervals/ecosystem mạnh; operational footprint trung bình.
- Dagster: asset-centric observability và developer experience tốt; migration/learning path mới.
- Prefect: nhẹ và Pythonic; governance/scheduling estate khác.

## Decision

Chọn Airflow 3.x. Local dùng LocalExecutor. DAG chỉ orchestration; ingestion library, dbt và quality runner là package/CLI độc lập. Dùng data intervals, Task SDK/asset events khi phù hợp, pools/timeouts và bounded dynamic mapping.

## Consequences

- Không port 38 DAG; rewrite theo source contract/data product.
- Không query external service ở DAG parse time.
- Không đặt large payload trong XCom.
- Executor scale-out chỉ khi measured concurrency/resource isolation yêu cầu.

## Reversal condition

Dagster POC có thể supersede nếu giảm ≥30% orchestration code/toil, lineage/asset checks rõ hơn và không làm yếu backfill/operations. Sunk cost hoặc popularity không là tiêu chí.
