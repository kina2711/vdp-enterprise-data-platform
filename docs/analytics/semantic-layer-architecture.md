# Kiến trúc Semantic Layer

## 1. Quyết định

Semantic truth được quản lý như code ngoài BI workbook. dbt Gold marts cung cấp grain/joins/measures đã chuẩn; metric contracts định nghĩa calculation/context; Superset và Power BI chỉ ánh xạ/presentation. Cube chưa là baseline và chỉ kích hoạt khi concurrency/caching/reuse chứng minh cần.

```mermaid
flowchart LR
    S["Certified Silver/Gold facts & dimensions"] --> M["Metric contracts as code"]
    M --> Q["Semantic validation & golden queries"]
    Q --> SS["Superset datasets/metrics"]
    Q --> PB["Power BI semantic model — optional"]
    Q --> API["Governed query/API — future"]
    SS --> D1["Decision dashboards"]
    PB --> D2["Enterprise dashboards"]
```

## 2. Semantic object types

- Entity: customer, booking, service session, order, payment, campaign, SKU, ticket.
- Dimension: conformed date/time, branch roles, employee roles, product/service, channel, campaign, customer segment.
- Measure: additive/semi-additive/non-additive, có aggregation rule.
- Metric: governed formula + filters + time + owner/action.
- Derived metric: ratio/rate/variance từ certified components cùng version.
- Access policy: row/column entitlement và masking.
- Freshness state: as-of, last successful refresh, stale reason.

## 3. Time roles

Booking created date, appointment date, check-in date, service date, order date, payment/cash-in date, accounting date, allocation date và as-of date là role-playing dimensions riêng. Default date phải được nêu trên từng metric; BI không tự đổi date context.

## 4. Metric composition

- Ratio tính từ aggregated numerator/denominator, không average row-level rate.
- Semi-additive balance chỉ cộng theo dimension cho cùng as-of; không cộng qua thời gian.
- Distinct customer phụ thuộc governed customer key/version; source-specific và enterprise customer không dùng lẫn.
- Currency có original/converted amount và FX version.
- Attribution, cost allocation, cohort, tier và churn metrics mang model/rule version.

## 5. Superset

Certified physical/virtual datasets chỉ dựa Gold/semantic views. Dashboard không chứa custom SQL business phức tạp. Dataset metrics được generated/synchronized từ metric contracts; cache key gồm metric/model version, RLS context, filter và freshness partition.

## 6. Power BI optional

Star schema, single-direction relationships mặc định, marked Date tables cho từng approved role, measures thay calculated columns khi phù hợp. Power Query chỉ connection/rename/type tối thiểu. DAX measure phải ánh xạ metric ID/version; không fork formula.

## 7. Version và parity

Golden query suite chạy cùng synthetic scenarios trên semantic reference, Superset và Power BI. Tolerance nêu rõ numeric/rounding/currency. Mismatch chặn certification. Breaking metric tạo major version và migration window.

## 8. Performance/security

Aggregate/materialized view chỉ khi benchmark chứng minh. Trino workload isolation, query timeout, cache, row limit và concurrency budget. RLS/CLS được test negative; detail customer/employee bị audit và aggregate fallback khi không đủ quyền.
