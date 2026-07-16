# Blueprint triển khai vật lý Iceberg / dbt / Trino

## 1. Mục đích và giới hạn

Đây là physical blueprint, chưa phải DDL production cuối cùng. Source datatype/PK, volume, engine compatibility và retention vẫn cần POC/owner evidence. Blueprint quy định shape và invariants để implementation không lệch thiết kế logic.

## 2. Catalog/schema layout

| Catalog/schema logic | Nội dung | Write owner | Read access |
|---|---|---|---|
| `lakehouse.raw_restricted` | CDC/API/file envelope, PII | ingestion | DE/DataOps hạn chế |
| `lakehouse.staging` | source-standardized | dbt/ingestion handoff | DE/AE |
| `lakehouse.intermediate` | private integration | dbt | AE |
| `lakehouse.core` | canonical fact/dim/bridge | dbt | AE/governed consumers |
| `lakehouse.marts_<domain>` | published data products | dbt | BI/analyst theo RBAC |
| `lakehouse.semantic_serving` | thin serving views/aggregates | dbt | Superset/Power BI service identities |
| `lakehouse.ml_curated` | point-in-time datasets | dbt/batch | approved research role |
| PostgreSQL `control` | run, watermark, contract, reconciliation metadata | platform services | service/ops roles |

## 3. Canonical fact column groups

Mỗi fact chọn đúng field cần thiết từ các nhóm:

1. **Identity:** fact/event SK, source namespace/key/version.
2. **Foreign keys:** role-playing dimension SK.
3. **Business times:** primary/secondary date/timestamp, source timezone/cut-off version.
4. **Measures:** signed quantity/amount, currency/UOM, numerator/denominator.
5. **Lifecycle:** operation/event/status/reason, original/reversal key.
6. **Governance:** contract version, classification tag, rule/allocation version.
7. **Operational audit:** source offset, ingested/processed time, model run, record hash.

Không copy mọi source column vào core fact. Raw/staging giữ provenance; descriptive attributes đi dimension.

## 4. Ví dụ shape — không phải DDL executable

```sql
-- Grain: một canonical economic order line version
fct_sale_line (
  sale_line_sk uuid not null,
  source_system_sk uuid not null,
  source_order_id varchar not null,
  source_line_id varchar not null,
  economic_version integer not null,
  customer_sk uuid not null,
  product_sk uuid not null,
  selling_branch_sk uuid not null,
  ordered_at timestamp(6) with time zone not null,
  ordered_date date not null,
  signed_quantity decimal(20,6) not null,
  signed_gross_amount decimal(20,4) not null,
  signed_discount_amount decimal(20,4) not null,
  signed_net_amount decimal(20,4) not null,
  currency_code char(3) not null,
  transaction_type_code varchar not null,
  is_internal_transaction boolean not null,
  contract_version varchar not null,
  model_run_id varchar not null,
  ingested_at timestamp(6) with time zone not null,
  processed_at timestamp(6) with time zone not null
)
```

Decimal precision là baseline cần POC; không dùng floating point cho tiền. Timestamp lưu timezone-aware/UTC semantics. Trino/Iceberg constraint không được giả định enforcement như OLTP; dbt contract/test và reconciliation là bắt buộc.

## 5. dbt materialization decision

| Model class | Baseline | Chuyển đổi khi |
|---|---|---|
| staging source nhỏ | view | repeated scan/latency vượt SLO |
| staging CDC lớn | incremental | luôn cần version/dedupe |
| intermediate one-use | ephemeral/view | compiled SQL quá lớn hoặc reuse cao |
| core events/facts | incremental Iceberg | append-only nếu source semantics cho phép |
| SCD/crosswalk | incremental merge | adapter compatibility được POC |
| mart atomic | table/incremental | tùy refresh/query SLO |
| aggregate/OBT | không mặc định | benchmark + parity + owner trigger |

## 6. Contract enforcement

Iceberg schema evolution + registry bảo vệ transport; dbt model contracts bảo vệ published columns/types; semantic contract bảo vệ metric. PK/FK logic kiểm bằng `unique`, `not_null`, `relationships`, interval/cardinality và reconciliation tests. Breaking grain/key/type phải tạo version mới và deprecation window.

## 7. Currency/UOM

Fact giữ transaction currency và native UOM. Reporting currency/standard quantity chỉ tạo khi có effective-dated FX/UOM conversion source, rate type, timestamp và rounding rule. Không overwrite native amount. Multi-currency sum bị chặn nếu chưa convert.

## 8. Access pattern

BI service account chỉ thấy allowlisted mart/semantic views; drill-through key tokenized. Customer/employee restricted dimensions expose secure view với column masking/RLS. Power BI Import extract được coi là downstream copy có owner/retention, không phải exception khỏi governance.

