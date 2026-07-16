# Chiến lược Catalog, Metadata và Lineage

## 1. Baseline control-first

```mermaid
flowchart LR
    G["Git: contracts, registry, policies, owners"] --> C["CI validators"]
    D["dbt manifest/catalog/tests/exposures"] --> I["Metadata index"]
    A["Airflow + OpenLineage runtime events"] --> I
    S["Schema Registry contracts"] --> I
    B["Superset / Power BI exposure metadata"] --> I
    Q["DQ + reconciliation results"] --> I
    C --> P["Publication gate"]
    I --> P
    P --> X["Search / impact / evidence"]
```

Phase đầu có thể dùng generated static documentation/index và OpenLineage backend nhẹ; không cần full catalog UI để đạt governance.

## 2. Lineage levels

| Level | Edge | Nguồn |
|---|---|---|
| L0 System | MySQL/API/file → Kafka/object/catalog/BI | architecture registry/runtime config |
| L1 Dataset | source object → raw/staging/core/mart | OpenLineage + dbt manifest/contracts |
| L2 Column | source field → transformed field | dbt SQL parser/manual STM for critical fields |
| L3 Semantic | mart field → metric → dashboard visual/exposure | semantic YAML + BI metadata |
| L4 Decision/action | metric/exception → action owner/workflow | dashboard/analytics spec |

MVP cần L1 toàn bộ published asset; L2 cho CDE; L3 cho governed KPI; L4 cho decision dashboards.

## 3. OpenMetadata activation trigger

Chỉ bật OpenMetadata POC khi ít nhất một trigger có evidence:

- số asset/source/consumer khiến static discovery/impact analysis chậm thường xuyên;
- nhiều persona cần search/glossary/ownership UI;
- manual lineage registry drift vượt threshold;
- connector coverage cho Airflow/dbt/Trino/Superset/Power BI đáp ứng use case;
- có resource budget, backup/upgrade/security owner;
- pilot một domain chứng minh giảm discovery/impact time hoặc tăng adoption.

Không bật chỉ để có screenshot catalog. Nếu POC không tạo adoption/remediation, giữ baseline file/dbt/OpenLineage.

## 4. Lineage confidence

| Status | Ý nghĩa |
|---|---|
| `runtime_confirmed` | edge quan sát từ job/run thành công và contract khớp |
| `design_confirmed` | approved dbt/contract dependency, chưa runtime |
| `inferred` | static SQL/catalog hypothesis |
| `unknown` | missing dynamic target/source view/BI link |

MAP-001/002/015/016 không được đổi thành confirmed nếu thiếu source view, dynamic target hoặc consumer evidence.

## 5. Security

Lineage event không chứa payload/PII/query literal có secrets. Connection URIs redact. Catalog search tôn trọng metadata sensitivity: tên/description restricted có thể cần che; access catalog không đồng nghĩa access data.

## 6. Freshness và drift

Nightly/CI check: desired vs observed asset; stale lineage edge; missing owner; model deleted nhưng dashboard còn dùng; contract/schema version mismatch; orphan table/topic; undocumented reverse feed; unregistered Power BI dataset/Superset chart.

## 7. Catalog onboarding order

Booking vertical slice → Customer identity → Sales/payment → Loyalty → Inventory → Marketing → Workforce → Executive. Mỗi domain chỉ onboard sau owner/contract/DQ/remediation; không crawl hàng trăm staging/reference assets rồi tạo catalog rác.

