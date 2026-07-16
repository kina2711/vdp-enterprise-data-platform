# Superset và Power BI Delivery Design

## 1. Vai trò công cụ

- Superset: baseline open-source cho portfolio/local lab, governed datasets, SQL/Trino access, dashboard exports, cache/RLS.
- Power BI: lựa chọn enterprise khi có license/gateway/consumer need; dùng star schema và shared metric contracts.
- Metric truth không nằm độc quyền trong bất kỳ công cụ nào.

## 2. Superset design

- Chỉ kết nối semantic views/Gold marts đã approved.
- Dataset naming/version/owner/classification/exposure đồng bộ registry.
- Metrics generated/mapped từ metric catalog; ad-hoc SQL Lab không được certify.
- Redis cache optional profile; cache timeout theo freshness/SLO, RLS context và sensitivity.
- Async query, row limit, timeout, Trino workload group và dashboard chart budget.
- RLS by branch/team/account/purpose; customer/employee detail audit.

## 3. Power BI design

- Import hoặc DirectQuery/composite chỉ sau performance/security POC.
- Star schema, surrogate keys, single direction; many-to-many qua governed bridge.
- Date table theo approved time roles; inactive relationship/USERELATIONSHIP dùng có kiểm soát.
- DAX measures mang metric ID/version; Power Query chỉ connection/type/rename nhẹ.
- Incremental refresh theo partition/event time; gateway/secrets managed ngoài file.
- RLS/OLS và workspace/app promotion tách môi trường.

## 4. Parity contract

| Aspect | Requirement |
|---|---|
| Formula | Cùng metric ID/version/components |
| Filter | Cùng inclusion/exclusion/default scope |
| Time | Cùng role/timezone/as-of/period |
| Currency | Cùng FX source/date/version/rounding |
| Identity | Cùng governed key/version |
| Security | Kết quả theo equivalent entitlement |
| Freshness | Cùng certified partition/as-of state |

## 5. Performance budget đề xuất

Không certify con số trước benchmark. Target thiết kế ban đầu: landing page giới hạn chart, query P95 theo tier, concurrency profile, cache hit và max scan budget được Phase 7 capacity plan khóa. Nếu không đạt: giảm chart/query, pre-aggregate có evidence, tune partition/join/stats/cache/workload; không copy logic sang extract tùy ý.

## 6. Dashboard-as-code và promotion

Export assets/version metadata trong Git; secrets/connections không commit. Promotion dev→test→prod-like dùng manifest, dependency validation, dataset/metric version check, RLS negative test, screenshot/layout review bằng synthetic data và rollback export trước.

## 7. Activation criteria Power BI

License/gateway available; persona cần Microsoft ecosystem/offline/distribution; connectivity/RLS/performance POC pass; ownership/support capacity tồn tại; parity automation đủ. Nếu fail, Superset remains baseline và chỉ giữ mapping specification.
