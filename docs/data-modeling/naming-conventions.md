# Quy ước đặt tên mô hình và cột

## 1. Model prefixes

| Prefix | Ý nghĩa | Ví dụ |
|---|---|---|
| `src_` | source declaration logic, không phải table vật lý | `src_menard` |
| `stg_<source>__<entity>` | chuẩn hóa đúng một source object | `stg_pancake__lead` |
| `int_<domain>__<purpose>` | intermediate private | `int_booking__lifecycle_events` |
| `dim_` | conformed dimension | `dim_customer` |
| `fct_` | atomic fact/event/transaction/snapshot | `fct_sale_line` |
| `bridge_` | many-to-many/crosswalk/allocation | `bridge_booking_sale` |
| `mart_<domain>__<subject>` | published domain product/view | `mart_operations__booking_sla` |
| `sem_` | thin semantic serving view nếu cần | `sem_finance__receivable_aging` |
| `ml_` | point-in-time curated dataset | `ml_customer__churn_observation` |

Không dùng brand làm top-level domain; source/brand chỉ xuất hiện ở staging hoặc dimension attribute. Không dùng `daily/full/7days/backup/tmp/final/new_v2` để mô tả strategy.

## 2. Column rules

- Surrogate: `<entity>_sk`; business/source ID: `<entity>_id`, luôn đi cùng source namespace khi cần.
- Boolean: `is_`, `has_`, `can_`; timestamp: `*_at`; date: `*_date`; duration: `*_seconds`/`*_minutes`.
- Amount luôn có currency: `gross_amount`, `currency_code`; nếu reporting currency thì suffix rõ.
- Quantity có UOM context: `quantity`, `uom_code`; ratio dùng `_ratio`, percentage chỉ khi unit thực sự 0–100.
- Signed movement ghi `signed_`; snapshot balance ghi `opening_`, `closing_`, `as_of_`.
- Audit: `_loaded_at` không mơ hồ; dùng `ingested_at`, `processed_at`, `model_run_id`, `contract_version`.
- Role-playing keys: `selling_branch_sk`, `service_branch_sk`, không `branch_sk` mơ hồ.

## 3. Status và reason

Status source giữ `source_status_code`; canonical status dùng `booking_status_code` v.v. Mapping versioned. Không nhồi nhiều lifecycle vào một `status`. Reason có domain (`cancel_reason`, `return_reason`, `adjustment_reason`).

## 4. Grain declaration template

```yaml
meta:
  grain: "Một dòng cho một ..."
  unique_key: ["..."]
  primary_business_time: "..."
  late_data_policy: "..."
  owner: "..."
  classification: "..."
  publication_status: "private|protected|published"
```

## 5. SQL conventions

CTE theo nhiệm vụ (`source`, `deduplicated`, `mapped`, `final`), explicit columns, không `select *` ở published model, cast/round có lý do, timezone/currency macro versioned, join cardinality test. KPI ratio không tính trong staging/core.

