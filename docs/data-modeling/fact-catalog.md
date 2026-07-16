# Danh mục Fact Models

## 1. Fact catalog xuyên domain

| Fact | Loại | Grain chính xác | Measures chính | Date/time roles | Ghi chú |
|---|---|---|---|---|---|
| `fct_marketing_touchpoint` | event/factless | một touchpoint do platform ghi nhận cho actor/session/ad tại event time | attributed cost candidate=không; count=1 | occurred, ingested | Không tự nhận attribution |
| `fct_ad_spend_daily` | periodic source fact | platform-account-campaign-adset-ad-creative-date-currency | spend, impressions, clicks, video views | spend date | Daily hợp lệ vì source quảng cáo công bố aggregate theo ngày |
| `fct_lead_event` | event | một thay đổi lifecycle của một lead | count=1, response duration derived | occurred | Created/qualified/assigned/disqualified |
| `fct_booking_event` | event | một source booking event/version | count=1 | event, appointment | Audit truth cho cancel/reschedule |
| `fct_booking_accumulating` | accumulating | một canonical booking | milestone durations, attempt counts | created, confirmed, appointment, check-in, completed, cancelled | Tối ưu SLA/funnel; rebuild được từ events |
| `fct_check_in_event` | event | một check-in attempt/event | count=1, match confidence | checked-in | FaceID evidence tách restricted; không đồng nghĩa service |
| `fct_service_execution` | transaction/event | một lần thực hiện một service cho customer/booking | quantity, duration, list/net amount candidate | started, completed | Không đồng nhất với sale line |
| `fct_service_employee_allocation` | allocation | một service execution-employee-role-allocation version | allocation ratio, allocated units/wage basis | service, allocated | Tổng tỷ lệ theo scope phải bằng 1 nếu rule yêu cầu |
| `fct_sale_line` | transaction | một canonical order line/version kinh tế | signed quantity, gross, discount, net, tax, COGS-when-known | ordered, fulfilled, posted | Sale dương; không nhúng payment/cash-in |
| `fct_return_line` | transaction | một return/refund line liên kết line gốc hoặc unresolved queue | signed return qty/amount (âm), cost reversal | returned, posted | Có original line key + link status/confidence |
| `fct_payment_transaction` | transaction | một payment/refund transaction | signed paid amount, fee, settlement amount | initiated, paid, settled | Payment không mặc nhiên là cash-in revenue |
| `fct_cash_in_allocation` | allocation | một payment transaction phân bổ tới sale/receivable/employee rule version | allocated amount, ratio | cash-in effective, allocated | MAP-006 cần Finance phê duyệt |
| `fct_revenue_employee_allocation` | allocation | một economic line-employee-role-rule-version | credited revenue/margin, ratio | sale/service, allocated | Không làm phồng tổng revenue |
| `fct_receivable_transaction` | transaction | một posting làm thay đổi công nợ của document/customer | debit, credit, signed balance movement | posted, due | Ledger truth |
| `fct_receivable_snapshot_daily` | periodic snapshot | customer-document-legal entity-currency cuối business day | opening, debit, credit, closing, overdue amount, aging buckets | snapshot date, due date | Semi-additive; reconcile ledger |
| `fct_inventory_movement` | transaction | một stock movement line cho item/from/to/location/lô | signed quantity, unit cost, value | effective, posted | Transfer có hai legs/roles, không phải revenue |
| `fct_inventory_position_snapshot` | periodic snapshot | item-location-owner-lot cuối snapshot instant | on-hand, reserved, available, inventory value, age | snapshot instant | Không cộng qua ngày |
| `fct_inventory_count_reconciliation` | transaction | một count session-item-location | system qty, counted qty, variance qty/value | counted, posted | Root cause adjustment |
| `fct_purchase_order_line` | transaction | một PO line/version | ordered/received/open qty, unit cost | ordered, expected, received | Supply analytics |
| `fct_service_card_entitlement` | transaction/state interval | một entitlement lot được cấp từ sale/program | issued qty/value, expiry, remaining derived | issued, valid from/to | Remaining không phải history truth |
| `fct_service_card_consumption` | event | một consume/reverse/transfer event của entitlement | signed consumed qty/value | occurred | Reconcile entitlement balance |
| `fct_voucher_lifecycle_event` | event | một voucher code lifecycle event | count=1, face value movement | issued, activated, redeemed, expired | Token/code phải mask |
| `fct_loyalty_point_transaction` | transaction | một posting vào point account | signed earned/redeemed/expired/adjusted points | occurred, expires | Balance derive từ ledger |
| `fct_customer_tier_event` | event | một tier assignment/change với rule version | count=1 | effective from/to, calculated | As-of loyalty; owner-rule required |
| `fct_support_ticket_event` | event | một ticket/conversation lifecycle event | count=1, response/resolution seconds derived | created, first response, resolved | SLA/CSAT liên kết riêng |
| `fct_employee_attendance_event` | event | một attendance/shift event | minutes candidate, count=1 | scheduled, check-in/out | PII restricted; workforce mart giới hạn |
| `fct_target_assignment` | periodic plan | target version cho org/employee/metric/period | target amount/count | effective period | Version + approval bắt buộc |
| `fct_partner_settlement` | transaction | một settlement line với partner/program/document | payable/receivable/fee | posted, settled | Voucher/consignment/partner |

## 2. Signed fact rules

- `fct_sale_line` giữ giao dịch bán dương; `fct_return_line` giữ return âm và liên kết original line. Semantic `net_sales` union signed economic movements.
- Cancellation trước khi economic posting không tạo revenue âm; nó là booking/order lifecycle event. Void sau posting phải có reversal.
- Refund payment âm không tự động đồng nghĩa returned quantity; hai fact reconcile bằng document linkage.
- COGS reversal theo policy kế toán và original cost layer, không lấy current product cost.
- Internal cross-brand/consignment được đánh dấu transaction/ownership type; consolidated metric loại trừ hoặc đối ứng theo policy Finance.

## 3. Degenerate dimensions

Document number, booking reference và ticket reference có thể nằm trên fact dưới dạng tokenized degenerate dimension để drill-through. Không đưa phone, voucher raw code hoặc biometric ID vào fact published.

## 4. Bridge facts cần thiết

Các quan hệ many-to-many không được flatten bằng cách nhân dòng:

- booking ↔ sale: `bridge_booking_sale` với link method/confidence/effective interval;
- payment ↔ document: `fct_cash_in_allocation`;
- service ↔ employee và sale ↔ employee: allocation facts;
- touchpoint ↔ conversion: `bridge_attribution_credit` theo model/version;
- commercial item ↔ underlying item: effective-dated mapping bridge.

Mỗi bridge phân bổ có denominator và test tổng credit/ratio theo partition nghiệp vụ.

## 5. Snapshot caveat

`fct_booking_accumulating`, receivable snapshot và inventory snapshot là các view phục vụ câu hỏi đặc thù. Chúng không thay event/ledger truth. Khi late event đến, snapshot có thể restate theo policy; mọi restatement lưu run/version và audit delta.

