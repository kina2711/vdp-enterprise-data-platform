# Thiết kế Data Mart theo Domain và Quyết định

## 1. Nguyên tắc publication

Mỗi mart là data product có owner, quyết định cần hỗ trợ, SLA, contract và reconciliation. Dashboard được thiết kế theo tuyến:

`KPI outcome → driver → dimension gây biến động → exception record → action owner`

Không tạo “KPI wall”. Ratio được tính ở semantic layer từ numerator/denominator của mart.

## 2. Operations / Booking Mart

**Quyết định:** phân bổ năng lực, giảm no-show/SLA breach, tìm bottleneck theo branch/employee/service.

| Thành phần | Thiết kế |
|---|---|
| Facts | booking event, booking accumulating, check-in, service execution, service employee allocation |
| Dimensions | date/time, customer, branch theo role, employee theo role, service, channel, status/reason |
| Driver tree | booking volume → confirm rate → arrival rate → service completion → duration/SLA; phân rã theo branch/service/slot/employee/source |
| Drill-through | booking reference token, last milestone, delay stage, exception owner |
| Không được suy luận | check-in = completed service; booking = sale; employee booking owner = service provider |

Star logic:

```mermaid
flowchart TB
    F["fct_booking_accumulating"] --> D1["dim_customer"]
    F --> D2["dim_branch — booking/service role"]
    F --> D3["dim_employee — care/owner role"]
    F --> D4["dim_service"]
    F --> D5["dim_channel"]
    F --> D6["dim_date/time — multiple roles"]
    E["fct_booking_event"] --> F
    X["fct_check_in_event"] --> F
    S["fct_service_execution"] --> F
```

## 3. Customer & Loyalty Mart

**Quyết định:** ưu tiên chăm sóc/giữ chân, đánh giá loyalty, hiểu lifecycle và giá trị khách hàng.

Facts: signed sale/return, payment/cash-in khi được duyệt, booking/service, entitlement/consumption, loyalty point/tier, support event. Dimensions: customer/history, channel, product/service, branch, campaign, tier, date.

Published products đề xuất:

- `mart_customer_360`: một customer current analytical profile, không chứa raw PII;
- `mart_customer_activity_daily`: customer-business date chỉ khi cần incremental feature/BI, derive từ events;
- `mart_customer_cohort`: cohort anchor/version/period explicit;
- `mart_customer_rfm`: as-of date + rule version; refund-aware;
- `mart_customer_retention`: cohort-period numerator/denominator;
- `mart_loyalty_effectiveness`: tier/program/promotion/customer segment-period;
- `mart_service_card_balance`: entitlement ledger balance current/as-of.

CLV baseline là realized historical contribution (revenue/gross margin nếu cost đầy đủ), không gọi là predictive CLV. Churn risk trong Phase 10 có thể rules-based; không tuyên bố mô hình ML.

## 4. Sales & Finance Mart

**Quyết định:** hiểu doanh thu, margin, cash-in, công nợ, profitability và allocation.

| Product | Grain | Guardrail |
|---|---|---|
| `mart_sales_line` | signed economic line | return/original link, currency, internal/consignment flags |
| `mart_sales_daily` | date-branch-channel-product-currency | aggregate từ signed fact, không second truth |
| `mart_payment_cash_in` | payment/allocation target | không publish cash-in credit trước Finance approval |
| `mart_receivable_aging` | customer-document-snapshot date | snapshot semi-additive; aging theo due date/timezone |
| `mart_profitability` | chosen decision grain-period | COGS/cost completeness và allocation version visible |
| `mart_employee_revenue_credit` | employee-role-period-line attribution | total allocation reconciliation |

Net margin chỉ publish khi Ads cost, COGS, refund, payment fee và operating-cost allocation đạt completeness threshold được Finance duyệt. Nếu chưa đủ, hiển thị `cost_completeness_status`, không thay missing cost bằng 0.

## 5. Inventory & Supply Mart

**Quyết định:** giảm out-of-stock/overstock/slow-moving và tìm root cause movement/forecast/supplier.

Facts: inventory movement, position snapshot, count reconciliation, purchase order line, sale/return. Dimensions: item, location, owner/legal entity, supplier, date, movement reason.

Products:

- current position và exception;
- aging/FIFO as-of, với opening/cost adjustment/negative stock policy;
- stockout duration và lost-sales proxy có nhãn assumption;
- slow-moving/turnover từ movement + average inventory, không cộng snapshot;
- reorder recommendation trong Phase 10 là decision-support rule, không ghi ngược tự động.

Consignment chuyển kho không tạo revenue. Ownership dimension/leg quyết định stock thuộc ai; doanh thu chỉ khi sold/reconciled theo Finance policy.

## 6. Marketing / Sales Funnel Mart

**Quyết định:** phân bổ ngân sách theo chất lượng conversion và profit, không chỉ ROAS.

Funnel grain được giữ theo event và bridge, không flatten:

`ad spend/touchpoint → lead → booking → service/order → payment → margin`

Products: channel/campaign performance, lead funnel, booking attribution, conversion value, budget scenario. Attribution models versioned: last eligible touch là baseline dễ giải thích; first/linear có thể so sánh; không gọi causal. Unmatched/ambiguous conversion luôn hiển thị.

ROAS = attributed revenue/ad spend; ROI/net margin yêu cầu cost completeness. Vì platform aggregate có hierarchy overlap, không cộng campaign + adset + ad cùng lúc.

## 7. Customer Support Mart

Ticket/conversation event → accumulating ticket view; KPI first response/resolution/SLA/CSAT. Root cause theo channel, reason, product/service, branch, lifecycle segment. Pancake API completeness phải đạt trước conversion/support publish.

## 8. Workforce Mart

Attendance, organization assignment, service allocation, target. Access hạn chế; không đưa salary/biometric vào general BI. Hiệu suất không được chỉ dựa doanh thu nếu allocation/routing/capacity khác nhau; cần denominator như scheduled hours/service opportunities.

## 9. Executive Mart

Không có executive fact độc lập tự tính lại số. Executive mart chỉ composition từ governed domain metric đã reconcile, kèm status: freshness, quality, cost completeness, owner và link drill-through. Chỉ publish sau domain marts.

## 10. Superset và Power BI

Cả hai sử dụng cùng semantic serving views/metric YAML. BI-specific layer chỉ chứa layout, interaction, RLS binding và visual calculation thuần trình bày. Parity test kiểm tra formula, time role, filter, currency, refund và row-level access bằng cùng synthetic fixtures.

