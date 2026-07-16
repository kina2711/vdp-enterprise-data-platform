# Chiến lược triển khai BI của VDP — Superset và Power BI

**Version:** 0.1  
**Status:** Proposed; final choice belongs to ADR-006  
**Principle:** One governed metric contract, multiple presentation tools.

## 1. Bối cảnh quyết định

VDP cần một BI tool open-source để toàn bộ local portfolio có thể chạy độc lập, đồng thời cần Power BI như lựa chọn enterprise vì khả năng semantic modeling, DAX, RLS, Microsoft ecosystem và distribution. Không được biến lựa chọn hai BI tool thành hai hệ thống định nghĩa KPI.

## 2. Các chế độ vận hành được xem xét

| Mode | Khi phù hợp | Ưu điểm | Hạn chế |
|---|---|---|---|
| Superset-only | Local/OSS portfolio, không có Power BI license/Fabric workspace | Reproducible trong Compose; gần SQL; chi phí thấp | Semantic modeling và enterprise distribution hạn chế hơn Power BI |
| Power BI-only | Doanh nghiệp đã chuẩn hóa Microsoft/Fabric và có license/gateway/operations | Semantic model, DAX, RLS, adoption tốt | License, gateway, deployment và vendor dependency |
| Dual BI | Cần portfolio OSS và mô phỏng enterprise Microsoft cùng lúc | Chứng minh portability và metric governance | Tăng test, maintenance và risk metric drift |

**Baseline:** Superset-only là release path bắt buộc cho local project; Power BI là optional capability. Dual BI chỉ được tuyên bố hoàn thành khi parity, security và refresh tests đạt.

## 3. Luồng đích

```mermaid
flowchart LR
    G["Gold facts, dimensions and marts"] --> C["Canonical metric contracts\ndbt/SQL/YAML"]
    C --> T["Trino governed views"]
    T --> S["Superset datasets and dashboards"]
    T --> P["Power BI semantic model\nImport or DirectQuery per ADR"]
    P --> R["Power BI reports"]
    C --> Q["Metric reconciliation suite"]
    S --> Q
    P --> Q
```

## 4. Ranh giới ownership của metric

### Nguồn canonical phía thượng nguồn

Các nội dung sau phải được định nghĩa trước BI:

- business definition, formula, grain và time basis;
- inclusions/exclusions, refund/cancel/internal sale;
- currency/timezone và effective date;
- dimensional compatibility;
- source lineage, owner, version và reconciliation tolerance.

### Phần riêng của Superset

- dataset configuration, chart, dashboard, filter và drill behavior;
- presentation-only calculation;
- RLS/access configuration theo capability được duyệt.

### Phần riêng của Power BI

- semantic relationships và role-playing dimensions;
- DAX measure chỉ để biểu diễn canonical metric hoặc time intelligence được version;
- calculation groups, display folders, formatting, RLS và report interactions;
- Import/DirectQuery, refresh và gateway configuration theo ADR.

Nếu DAX thay đổi business meaning, canonical metric contract phải được cập nhật và phê duyệt trước. Không sửa KPI chỉ trong report.

## 5. Quản lý source và triển khai

- Ưu tiên Power BI Project artifacts (PBIP/PBIR/TMDL) để diff và version control nếu ADR chấp nhận trạng thái preview của tính năng.
- Không commit local cache, credentials, `localSettings.json`, generated data hoặc secrets.
- PBIX không được là nguồn chân lý duy nhất vì khó review/diff; nếu cần trao đổi PBIX, quản lý như release artifact có checksum/version.
- Deployment Power BI/Fabric là optional profile và cần workspace/license/credential owner; local Superset path không phụ thuộc Fabric.
- Dev/Test/Prod parameters, data-source credentials và workspace IDs không hard-code trong report source.

## 6. Quyết định kết nối

ADR-006 phải lựa chọn cho từng domain:

- Import: phù hợp dashboard analytical, hiệu năng tốt, cần refresh schedule/capacity.
- DirectQuery: phù hợp freshness cao hơn nhưng phụ thuộc Trino/query performance/concurrency.
- Composite: chỉ khi nhu cầu rõ và test semantics đầy đủ.

Không chọn cùng một mode cho mọi domain. Booking có thể cần freshness cao hơn; Finance/Executive thường phù hợp scheduled import nếu SLA cho phép.

## 7. Các kiểm thử bắt buộc

- Metric parity giữa canonical SQL, Superset và Power BI.
- Row count/control-total reconciliation tại cùng filter/as-of time.
- DAX filter-context và dimensional compatibility tests.
- RLS/PII role tests.
- Refresh/gateway failure, stale-data indicator và alert tests.
- Performance/concurrency test cho Import/DirectQuery path.
- Deployment rollback và report/semantic-model compatibility test.

## 8. Cấu trúc Power BI dự kiến

```text
bi/power-bi/
├── README.md
├── shared/
│   ├── themes/
│   └── parameters/
├── operations/
├── customer-loyalty/
├── finance/
├── inventory/
├── marketing/
└── executive/
```

Mỗi domain project nên tách report và semantic model theo PBIP structure do Power BI Desktop sinh ra. Không tự tạo thủ công opaque project metadata khi chưa có schema/tool validation.

## 9. Tiêu chí hoàn thành

- [ ] ADR-006 chỉ rõ mode Superset-only, Power BI-only hoặc dual BI theo environment/domain.
- [ ] Canonical metric contract được owner phê duyệt trước report.
- [ ] Report chỉ đọc governed Gold/semantic views, không đọc Raw/Bronze/source staging.
- [ ] Metric parity và reconciliation pass trong approved tolerance.
- [ ] RLS, PII, freshness indicator, refresh/gateway và deployment behavior được test.
- [ ] Source-control strategy ghi rõ PBIP preview risk; cache/credential/generated data bị loại khỏi Git.
- [ ] Dashboard trả lời outcome, anomaly, root cause, affected entity và next action.
