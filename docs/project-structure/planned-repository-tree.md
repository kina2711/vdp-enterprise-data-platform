# Cây repository mục tiêu

**Chú thích:** Đây là planned tree. Phase 4 không tạo các file implementation bên dưới. Ký hiệu `(optional)` chỉ được scaffold khi trigger/ADR liên quan cho phép.

```text
vdp-data-pipeline/
├── .github/
│   ├── CODEOWNERS
│   ├── dependabot.yml
│   ├── pull_request_template.md
│   └── workflows/
│       ├── ci.yml
│       ├── integration.yml
│       ├── security.yml
│       ├── docs.yml
│       └── release.yml
├── .devcontainer/
│   ├── devcontainer.json
│   └── Dockerfile
├── .data-os/                       # project state; không phải runtime dependency
├── config/
│   ├── default.yml
│   ├── environments/
│   │   ├── local.yml
│   │   ├── ci.yml
│   │   └── production-reference.yml
│   ├── logging.yml
│   └── schemas/
│       └── platform-config.schema.json
├── contracts/
│   ├── README.md
│   ├── sources/
│   │   ├── synthetic_mysql/
│   │   ├── pancake_like_api/
│   │   ├── ads_platforms/
│   │   └── governed_files/
│   ├── events/
│   │   ├── booking/
│   │   ├── sale/
│   │   └── payment/
│   ├── data-products/
│   │   ├── operations/
│   │   ├── customer_loyalty/
│   │   ├── sales_marketing/
│   │   ├── finance/
│   │   └── inventory/
│   └── compatibility/
├── synthetic-data/
│   ├── pyproject.toml
│   ├── src/vdp_generator/
│   │   ├── cli.py
│   │   ├── config.py
│   │   ├── identity.py
│   │   ├── customers.py
│   │   ├── bookings.py
│   │   ├── services.py
│   │   ├── sales.py
│   │   ├── payments.py
│   │   ├── employees.py
│   │   ├── products.py
│   │   ├── inventory.py
│   │   ├── loyalty.py
│   │   ├── marketing.py
│   │   └── mutations.py
│   ├── sql/schema.sql
│   ├── config/
│   ├── scenarios/
│   └── tests/
├── ingestion/
│   ├── pyproject.toml
│   ├── src/vdp_ingestion/
│   │   ├── cli.py
│   │   ├── config.py
│   │   ├── contracts.py
│   │   ├── state/
│   │   ├── raw/
│   │   ├── database/
│   │   ├── api/
│   │   ├── files/
│   │   └── telemetry/
│   ├── adapters/
│   │   ├── pancake_like/
│   │   ├── ads/
│   │   └── governed_file/
│   └── tests/
├── orchestration/
│   ├── airflow.cfg.template
│   ├── dags/
│   │   ├── source_ingestion/
│   │   ├── data_products/
│   │   ├── maintenance/
│   │   └── recovery/
│   ├── include/
│   ├── plugins/
│   └── tests/
├── transform/
│   └── dbt/
│       ├── dbt_project.yml
│       ├── packages.yml
│       ├── profiles.yml.example
│       ├── models/
│       │   ├── sources/
│       │   ├── staging/
│       │   ├── intermediate/
│       │   ├── core/
│       │   │   ├── dimensions/
│       │   │   ├── facts/
│       │   │   └── bridges/
│       │   ├── marts/
│       │   │   ├── operations/
│       │   │   ├── customer_loyalty/
│       │   │   ├── sales_marketing/
│       │   │   ├── finance/
│       │   │   ├── inventory/
│       │   │   └── workforce/
│       │   ├── semantic_serving/
│       │   └── ml/
│       ├── macros/
│       ├── snapshots/
│       ├── seeds/                  # chỉ small synthetic reference, review bắt buộc
│       ├── tests/
│       └── analyses/
├── processing/
│   └── spark/                      # optional scale-test profile
│       ├── pyproject.toml
│       ├── src/vdp_spark/
│       ├── jobs/
│       └── tests/
├── semantic/
│   ├── README.md
│   ├── metrics/
│   ├── dimensions/
│   ├── access/
│   ├── validation/
│   └── exports/
├── bi/
│   ├── shared/
│   │   ├── kpi-catalog/
│   │   ├── wireframes/
│   │   ├── themes/
│   │   └── parity-tests/
│   ├── superset/
│   │   ├── assets/
│   │   ├── dashboards/
│   │   ├── datasets/
│   │   └── roles/
│   └── power-bi/                   # optional, source format only
│       ├── README.md
│       ├── operations/
│       ├── customer-loyalty/
│       ├── sales-marketing/
│       ├── finance/
│       └── inventory/
├── delivery/
│   ├── pyproject.toml
│   ├── src/vdp_delivery/
│   │   ├── outbox/
│   │   ├── ledger/
│   │   ├── clients/
│   │   └── policies/
│   └── tests/
├── infrastructure/
│   ├── compose/
│   │   ├── compose.yml
│   │   ├── compose.dev.yml
│   │   ├── compose.cdc.yml
│   │   ├── compose.bi.yml
│   │   ├── compose.observability.yml
│   │   └── compose.scale-test.yml
│   ├── images/
│   │   ├── airflow/
│   │   ├── kafka-connect/
│   │   └── test-runner/
│   ├── mysql/
│   ├── postgres/
│   ├── kafka/
│   ├── connect/
│   ├── apicurio/
│   ├── seaweedfs/
│   ├── lakekeeper/
│   ├── trino/
│   ├── airflow/
│   ├── superset/
│   ├── bootstrap/
│   ├── migrations/
│   └── backup/
├── observability/
│   ├── prometheus/
│   ├── grafana/
│   │   ├── dashboards/
│   │   └── provisioning/
│   ├── alerts/
│   ├── openlineage/
│   └── loki/                       # optional
├── governance/
│   ├── ownership/
│   ├── classifications/
│   ├── quality/
│   │   ├── rules/
│   │   ├── reconciliation/
│   │   └── soda/                   # optional
│   ├── lineage/
│   ├── catalog/
│   │   └── openmetadata/           # optional
│   ├── retention/
│   └── audit/
├── security/
│   ├── access-control/
│   ├── masking/
│   ├── secrets/
│   ├── threat-model/
│   └── tests/
├── notebooks/
│   ├── README.md
│   ├── exploratory/
│   ├── analytics/
│   └── validation/
├── tests/
│   ├── README.md
│   ├── contract/
│   ├── integration/
│   │   ├── core/
│   │   ├── cdc/
│   │   ├── bi/
│   │   └── observability/
│   ├── end_to_end/
│   ├── reconciliation/
│   ├── security/
│   ├── recovery/
│   ├── performance/
│   └── fixtures/                   # deterministic synthetic configs, không row dump
├── poc/
│   ├── README.md
│   ├── plans/
│   ├── harness/
│   └── results/                    # summary/redacted; raw logs ignored
├── scripts/
│   ├── assessment/
│   ├── bootstrap/
│   ├── ci/
│   ├── data-guard/
│   ├── release/
│   └── maintenance/
├── docs/
│   ├── 01-current-state/
│   ├── roadmap/
│   ├── architecture/
│   ├── technology/
│   ├── project-structure/
│   ├── business-analysis/
│   ├── data-modeling/
│   ├── governance/
│   ├── dataops/
│   ├── analytics/
│   ├── mappings/
│   ├── release/
│   └── portfolio/
├── runbooks/
│   ├── local-platform/
│   ├── ingestion/
│   ├── recovery/
│   ├── data-quality/
│   ├── security/
│   └── bi/
├── .dockerignore
├── .editorconfig
├── .env.example
├── .gitattributes
├── .gitignore
├── .pre-commit-config.yaml
├── LICENSE
├── NOTICE.md
├── README.md                       # draft M04, final positioning M17
├── SECURITY.md
├── CONTRIBUTING.md
├── Taskfile.yml
├── pyproject.toml
├── uv.lock
└── versions.lock.yml
```

## 2. Vì sao không đặt Compose ở root

`infrastructure/compose/` gom base và overlays, tránh sáu file Compose làm root nhiễu. `Taskfile.yml` là public entry point nên user không cần nhớ nhiều `-f`. Root chỉ giữ contract/discovery files.

## 3. Terraform/Kubernetes disposition

Không tạo active `terraform/` hoặc `kubernetes/` ở baseline vì ADR-010 chưa có provider/environment. Khi trigger production được đáp ứng, tạo `infrastructure/terraform/<provider>/` hoặc `infrastructure/kubernetes/` bằng ADR mới; tránh placeholder giả production-readiness.

## 4. Empty directory policy

Git không lưu empty directory. Không dùng `.gitkeep` hàng loạt. Một module chỉ được scaffold khi có ít nhất `README.md` mô tả owner/interface hoặc một artifact thật thuộc milestone hiện hành.
