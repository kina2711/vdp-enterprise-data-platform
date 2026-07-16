# Phase 10 — Business Analytics & Decision Support

**Mã tài liệu:** VDP-P10-AN  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt tại G10 ngày 16/07/2026  
**Phạm vi:** Thiết kế analytics/semantic/dashboard/study; chưa triển khai hoặc publish runtime  
**Owner:** BI & Analytics Architect; Metric/Data/Business Owner chịu trách nhiệm phê duyệt theo domain

## 1. Mục tiêu

Xây dựng hệ thống analytics giúp người dùng hiểu điều gì xảy ra, điều gì bất thường, driver nào đóng góp, đối tượng nào bị ảnh hưởng, cần hành động gì và kết quả hành động được đo ra sao. Dashboard chỉ hiển thị số mà không hỗ trợ quyết định không đủ điều kiện certification.

## 2. Bộ tài liệu

| File | Vai trò |
|---|---|
| [analytics-operating-model.md](analytics-operating-model.md) | Product lifecycle, persona, cadence, ownership, intake và certification |
| [decision-and-kpi-framework.md](decision-and-kpi-framework.md) | MECE, logic/driver tree, KPI decomposition và decision canvas |
| [semantic-layer-architecture.md](semantic-layer-architecture.md) | Metric-as-code, conformed dimensions, serving và dual-BI parity |
| [metric-catalog.csv](metric-catalog.csv) | KPI/measure theo domain với grain/time/formula/status/owner/action |
| [driver-trees.md](driver-trees.md) | Driver tree Booking, Finance, Inventory, Marketing, Customer/Loyalty và Executive |
| [analytical-mart-register.csv](analytical-mart-register.csv) | Mart/grain/keys/measures/consumers/quality/access/freshness |
| [metric-lineage-and-traceability.csv](metric-lineage-and-traceability.csv) | Metric→rule→source→mart→semantic→dashboard→test→owner |
| [metric-validation-and-reconciliation.md](metric-validation-and-reconciliation.md) | Control totals, parity, late data, restatement và certification |
| [dashboard-portfolio.csv](dashboard-portfolio.csv) | Portfolio dashboard, persona, decision, cadence, pages và priority |
| [dashboard-booking-operations.md](dashboard-booking-operations.md) | Operational/diagnostic Booking decision product |
| [dashboard-finance-ar-cash-margin.md](dashboard-finance-ar-cash-margin.md) | AR/cash/revenue/margin decision product |
| [dashboard-inventory-ecommerce.md](dashboard-inventory-ecommerce.md) | Inventory/OOS/overstock/replenishment decision product |
| [dashboard-marketing-profitability.md](dashboard-marketing-profitability.md) | Ads→lead→booking→order→margin decision product |
| [dashboard-customer-loyalty.md](dashboard-customer-loyalty.md) | Lifecycle/cohort/RFM/loyalty/churn decision product |
| [dashboard-customer-support.md](dashboard-customer-support.md) | Ticket/SLA/root-cause/action decision product |
| [dashboard-executive.md](dashboard-executive.md) | Cross-domain executive outcome/driver/risk view |
| [anomaly-root-cause-and-action-framework.md](anomaly-root-cause-and-action-framework.md) | Baseline, materiality, diagnostic flow và action handoff |
| [analytical-study-backlog.csv](analytical-study-backlog.csv) | Các bài phân tích chuyên sâu, hypothesis, method, dependency và success |
| [superset-powerbi-delivery.md](superset-powerbi-delivery.md) | Superset baseline, Power BI option, RLS/cache/performance/parity |
| [analytics-acceptance-and-uat.md](analytics-acceptance-and-uat.md) | Decision scenario UAT, metric parity và adoption/outcome validation |
| [phase-10-quality-gate.md](phase-10-quality-gate.md) | G10, decisions, blockers, QA và approval record |

## 3. Trạng thái metric

- `DRAFT`: có business question nhưng chưa đủ authority/formula/source.
- `DEFINED`: definition/formula/grain/time/filter đã lập nhưng chưa reconcile.
- `VALIDATED`: tests và reconciliation trên synthetic scenario pass.
- `CERTIFIED`: owner phê duyệt, source/mart/semantic/access/freshness/evidence đầy đủ.
- `DEPRECATED`: có replacement và thời hạn.
- `BLOCKED_BY_OWNER`: không được trình bày như business truth hoặc dùng trong quyết định production.

## 4. Ranh giới

- Tableau Prep metadata chỉ giúp inventory/hypothesis; không copy workbook logic mù quáng.
- Không dùng dữ liệu thật để tính KPI, tạo screenshot, UAT hoặc analytical finding.
- Không đưa business transformation phức tạp vào Superset, DAX hoặc Power Query.
- Không tuyên bố “root cause” mang tính nhân quả nếu chỉ có phân tích mô tả/quan sát; dùng “contributing driver” khi chưa có causal evidence.
- Phase 10 thiết kế deliverables; actual insight/recommendation chỉ được phát hành sau runtime data, validation và owner sign-off.

## 5. Điểm dừng

G10 đã được phê duyệt. Các specification trở thành baseline thiết kế analytics; actual runtime implementation và metric certification vẫn cần execution authorization, DoR và owner sign-off.
