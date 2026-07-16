# Sổ đăng ký nguồn công nghệ chính thức

**Ngày kiểm tra:** 16/07/2026  
**Quy tắc:** Ưu tiên documentation/repository chính thức; version được pin ở Phase 4 sau compatibility POC.

| Technology/fact | Official source | Architectural use |
|---|---|---|
| Debezium MySQL snapshot/binlog/schema history/restart | https://debezium.io/documentation/reference/stable/connectors/mysql.html | ADR-003 và POC-02 |
| Debezium architecture/Kafka Connect | https://debezium.io/documentation/reference/architecture.html | CDC component boundary |
| Kafka KRaft combined role limitation | https://kafka.apache.org/documentation/#kraft | Local vs production boundary |
| Apache Iceberg Kafka Connect sink | https://iceberg.apache.org/docs/latest/kafka-connect/ | CDC→L0 sink |
| Iceberg maintenance/snapshot/compaction | https://iceberg.apache.org/docs/latest/maintenance/ | Maintenance cost/control |
| Iceberg REST catalog properties | https://iceberg.apache.org/docs/latest/catalog-properties/ | Catalog portability/auth |
| Trino Iceberg connector/DML/maintenance | https://trino.io/docs/current/connector/iceberg.html | ADR-005/POC-04/05 |
| Trino MERGE | https://trino.io/docs/current/sql/merge.html | Incremental models |
| Airflow data intervals/best practices | https://airflow.apache.org/docs/apache-airflow/stable/faq.html | Deterministic orchestration |
| Airflow authoring/scheduling | https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/index.html | Task/asset design |
| Lakekeeper deployment/REST endpoint | https://docs.lakekeeper.io/getting-started/ | ADR-004 |
| Lakekeeper Trino engine/auth guidance | https://docs.lakekeeper.io/docs/latest/engines/ | Security/interoperability POC |
| Apache Polaris alternative | https://polaris.apache.org/guides/quickstart/ | Catalog reversal candidate |
| SeaweedFS repository/license/S3 | https://github.com/seaweedfs/seaweedfs | Local object-store candidate |
| MinIO archive/source-only/support state | https://github.com/minio/minio | Rejection evidence |
| Soda Core/data contracts | https://docs.soda.io/overview-main | Optional DQ candidate |
| Superset documentation | https://superset.apache.org/docs/intro | BI baseline |
| OpenMetadata documentation | https://docs.open-metadata.org/ | Deferred metadata candidate |

## Source review controls

- Không copy example credentials từ documentation vào repository.
- Official quickstart không được xem là production topology.
- Release note và compatibility matrix phải được đóng băng theo image digest trong Phase 4.
- Nếu official repository archive, license đổi hoặc critical compatibility thay đổi, ADR liên quan tự động chuyển sang review.
