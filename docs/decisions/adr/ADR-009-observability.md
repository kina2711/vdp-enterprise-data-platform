# ADR-009 — Observability và alerting

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** DataOps
- **Review:** Sau failure-injection POC và 30 ngày toil log

## Decision

Prometheus + Grafana là baseline cho service/pipeline/data SLI. Structured stdout logs và correlation IDs là baseline log. Loki chỉ bật khi incident evidence chứng minh cần cross-service log search/retention. OpenLineage cung cấp run/dataset lineage event.

## SLI tối thiểu

CDC lag/binlog headroom, Kafka consumer lag, sink commit age, Airflow run/task outcome, L0/L3 freshness, row/reconciliation status, Trino query success/latency, object/catalog errors, BI query/refresh success và restore-test age.

## Alert contract

Mỗi alert có severity, owner, affected data product/business decision, threshold/window, dedup, runbook và escalation. Alert “service down” không đủ nếu data stale hoặc sai nhưng service vẫn up.

## Trade-off

Không bật Loki giảm service/disk/toil nhưng log search ban đầu hạn chế. Trigger bật: MTTR bị ảnh hưởng bởi log correlation, log volume > manual inspect, hoặc audit retention requirement.
