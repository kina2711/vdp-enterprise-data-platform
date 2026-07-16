# Dependency, compatibility và versioning

## 1. Nguyên tắc

- Không dùng image tag `latest`.
- Human-readable version pin đi cùng immutable digest khi release.
- Một `versions.lock.yml` ghi compatibility matrix cho MySQL, PostgreSQL, Airflow, Kafka, Connect/Debezium, Apicurio, Iceberg connector, SeaweedFS, Lakekeeper, Trino, dbt/dbt-trino, Superset và observability stack.
- Chỉ pin sau khi POC/smoke test xác nhận combination, không pin từng product độc lập.

## 2. Python dependency model

Root dùng `uv` workspace/lock file nếu Phase 4 scaffold POC xác nhận phù hợp; package runtime khai báo dependency tối thiểu, tool/dev groups ở root. `uv.lock` được commit. Không duy trì song song `requirements.txt`, Poetry lock và uv lock.

| Group | Nội dung | Install scope |
|---|---|---|
| `dev` | lint, type, pytest, docs | contributor/CI |
| `synthetic` | Faker/numpy/config/DB client | generator image |
| `ingestion` | HTTP/DB/S3/state/telemetry | ingestion runner |
| `delivery` | HTTP/client/state | reverse delivery runner |
| `spark` | PySpark/Iceberg integration | optional image only |

## 3. Schema and contract versioning

- Event schemas: SemVer-like contract version; compatibility enforced by registry/CI.
- Source contracts: version + effective date + owner; breaking source change tạo new version/migration plan.
- dbt model contracts: breaking published column/grain semantics cần deprecation window.
- KPI: metric ID ổn định, formula version và effective date; dashboard tham chiếu metric version.
- Config schema: reject unknown/breaking keys; deprecation documented.

## 4. Container image policy

- Base image tối thiểu, supported và scanned.
- Build context giới hạn bằng `.dockerignore`; không gửi dataset/docs evidence không cần thiết.
- Run non-root khi component hỗ trợ.
- Record source image, license, SBOM, signature/digest và CVE exception owner/expiry.
- Custom Kafka Connect image là nơi duy nhất ghép Debezium, Apicurio converter và Iceberg sink; không download connector lúc container startup.

## 5. Upgrade classes

| Class | Ví dụ | Gate |
|---|---|---|
| Patch | security/bug fix same compatible line | unit + integration smoke + restore awareness |
| Minor | Airflow/Trino/dbt feature release | compatibility matrix + core/cdc/dbt/BI tests |
| Major | Kafka/Iceberg/Airflow major | ADR review, backup/rollback, full POC subset |
| Contract breaking | schema/grain/metric | owner approval, dual-version/deprecation, consumer tests |

## 6. Optional component isolation

Spark, Soda, OpenMetadata, Loki, Cube hoặc Power BI tooling không được thêm vào root default dependency. Mỗi optional module có lock/image/profile riêng và không làm `task test:core` cần tải dependency của nó.

## 7. License and lifecycle gate

`versions.lock.yml` phải ghi license và upstream status. Repository bị archive, distribution/support/license thay đổi hoặc critical CVE không có fix sẽ mở ADR review. Đây là control đã loại MinIO khỏi baseline Phase 3.
