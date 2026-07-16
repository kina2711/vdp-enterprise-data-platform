# Phase 3 — Đánh giá và lựa chọn công nghệ

**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt tại G3 ngày 16/07/2026  
**Phạm vi:** Chỉ áp dụng cho VDP Enterprise Data Platform greenfield  
**Owner:** Project Owner / Principal Data Architect

## 1. Mục đích

Phase 3 chuyển kiến trúc logic đã duyệt tại G2 thành một stack tối thiểu nhưng đủ khả năng chứng minh CDC, lakehouse, analytics engineering, BI và vận hành enterprise. Việc lựa chọn dựa trên NFR, correctness, khả năng vận hành 15–20 giờ/tuần, chi phí và khả năng đảo quyết định; không dựa trên độ phổ biến hoặc độ dài danh sách công nghệ.

Hệ thống đích vẫn là sản phẩm greenfield độc lập, synthetic-only. Không có nội dung nào trong Phase 3 cho phép đọc, tải hoặc biến đổi dữ liệu thật trong `VDP_Base/dataset/**`.

## 2. Kết luận điều hành

Kiến trúc được đề xuất là **Selective Open Lakehouse**, không phải PostgreSQL-only và cũng không phải full-stack luôn bật.

| Capability | Quyết định đề xuất | Chế độ |
|---|---|---|
| Synthetic OLTP | MySQL, bật row-based binlog | Core |
| Control/metadata DB | PostgreSQL, database/schema tách theo workload | Core |
| Orchestration | Apache Airflow 3.x; LocalExecutor local, executor scale-out theo trigger | Core |
| CDC | Debezium MySQL + Kafka Connect + Apache Kafka KRaft | Profile `cdc` |
| Event schema | Apicurio Registry; Avro cho governed CDC contract | Profile `cdc` |
| CDC lake sink | Apache Iceberg Sink Connector for Kafka Connect | Profile `cdc` |
| Batch/API/file | Python contract-first framework; `dlt` chỉ POC, không là dependency core | Core |
| Object storage local | SeaweedFS S3 endpoint; không chọn MinIO | Core lakehouse |
| Table format/catalog | Apache Iceberg v2 + Parquet + Lakekeeper Iceberg REST Catalog | Core lakehouse |
| Query engine | Trino | Core lakehouse |
| Business transformation | dbt Core + `dbt-trino` | Core |
| Distributed processing | Spark chỉ profile `scale-test`/maintenance khi trigger đạt | Optional |
| Data quality | dbt tests + contract/reconciliation Python; Soda Core POC ở boundary | Core + optional |
| Technical metadata | dbt artifacts + OpenLineage trước; OpenMetadata hoãn tới trigger | Core + optional |
| Semantic/BI | Governed marts/metrics + Superset; Power BI optional; Cube hoãn | Core + optional |
| Observability | OpenTelemetry/OpenLineage events, Prometheus + Grafana; Loki optional | Core + optional |
| Deployment | Docker Compose cho local/CI integration; production-reference container-neutral | Core |

## 3. Bộ tài liệu

| Artifact | Nội dung |
|---|---|
| [technology-strategy.md](technology-strategy.md) | Nguyên tắc, target stack, luồng xuyên suốt và boundary |
| [decision-matrix.md](decision-matrix.md) | So sánh ba architecture option và quyết định theo capability |
| [component-catalog.md](component-catalog.md) | Vai trò, lý do, trade-off, alternative, best practice của từng component |
| [environment-profiles.md](environment-profiles.md) | Core/CDC/BI/observability/scale-test profiles và resource guard |
| [integration-blueprint.md](integration-blueprint.md) | Interface, ownership, failure và contract giữa các component |
| [poc-acceptance-plan.md](poc-acceptance-plan.md) | POC, benchmark, failure injection và acceptance gate |
| [cost-toil-model.md](cost-toil-model.md) | Cost scenario, service count, toil budget và trigger scale |
| [official-source-register.md](official-source-register.md) | Nguồn chính thức và tình trạng công nghệ tại ngày đánh giá |
| [technology-requirements-traceability.csv](technology-requirements-traceability.csv) | NFR/requirement → decision → POC evidence |
| [phase-3-quality-gate.md](phase-3-quality-gate.md) | Cổng G3 và quyết định cần chủ dự án duyệt |
| [../decisions/adr](../decisions/adr/) | Bộ ADR-001 đến ADR-010 |

## 4. Claim boundary

- “Production-reference” là thiết kế triển khai và control mục tiêu, không phải bằng chứng hệ thống local đã HA.
- Mục tiêu một tỷ fact rows là design ceiling. Chỉ profile 1M/10M/100M được benchmark nếu phần cứng cho phép.
- Version cụ thể chỉ được pin ở Phase 4 sau compatibility matrix và POC; không dùng tag `latest`.
- G3 phê duyệt stack không đồng nghĩa component đã được cài đặt, kiểm thử hay production-ready.

## 5. Điểm dừng

G3 đã được xác nhận. Phase 4 được phép thiết kế repository contract; chưa triển khai runtime/POC trước khi G4 xác nhận phạm vi scaffold.
