# ADR-007 — Data Quality, metadata và lineage

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** Data Governance / Analytics Engineering
- **Review:** Phase 6 hoặc khi trigger catalog đạt

## Decision

- Core DQ: dbt tests, Python/SQL contract tests và business reconciliation.
- Core lineage: dbt artifacts/exposures + OpenLineage events + versioned owner/contract files.
- Soda Core: optional POC cho raw/source data contracts.
- OpenMetadata: deferred.
- Great Expectations: không chọn baseline.

## Rationale

MVP cần control hiệu lực, không cần ba UI/DSL. dbt gần model; Python/SQL phù hợp cross-layer/control totals. OpenLineage tạo run/dataset events. Soda chỉ có giá trị nếu lấp raw contract gap mà không trùng dbt. OpenMetadata chỉ tạo value khi discovery/asset scale tăng.

## Trigger OpenMetadata

Ít nhất một: ≥100 published assets, ≥3 persona tự discovery, lineage impact analysis thủ công >2 giờ/tuần, hoặc governance owner yêu cầu catalog workflow. Trước trigger, metadata stack làm tăng DB/search/ingestion toil.

## Controls

Failed-row samples mặc định tắt/redact; không emit PII payload vào metadata/lineage. DQ fail chặn publication theo severity và phải có owner/runbook.
