# ADR-005 — Query, transformation và distributed processing

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** Analytics Engineering / Data Engineering
- **Review:** Sau benchmark 1M/10M/100M

## Options

1. Trino + dbt Core; Spark optional.
2. Spark cho mọi transform/query.
3. PostgreSQL + dbt-postgres.
4. DuckDB-centric.

## Decision

Chọn Trino làm query/DML/maintenance engine và dbt Core + `dbt-trino` làm business transformation. Spark không chạy mặc định; chỉ profile `scale-test` hoặc maintenance/backfill khi trigger đạt.

## Rationale

Trino hỗ trợ Iceberg `INSERT/UPDATE/DELETE/MERGE`, optimize, snapshot expiration và interactive BI. dbt đưa rule ra khỏi Airflow/Tableau. Một engine SQL chính giảm logic duplication.

## Trigger bật Spark

- P95 job 100M vượt window sau tuning hợp lý.
- Compaction/manifest rewrite không đạt maintenance window.
- Skew/backfill cần distributed compute mà Trino không giải quyết ổn định.
- Cần algorithm/DataFrame transform không phù hợp SQL.

## Risks/mitigation

Adapter và engine release nhanh: Phase 4 pin compatibility matrix; integration test `dbt build`, incremental merge, deletes, schema evolution, rollback. DuckDB được phép cho unit/dev query nhỏ nhưng không trở thành alternate production truth.
