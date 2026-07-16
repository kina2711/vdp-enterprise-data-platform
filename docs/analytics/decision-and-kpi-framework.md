# Decision và KPI Framework

## 1. Decision canvas bắt buộc

| Thành phần | Câu hỏi |
|---|---|
| Persona | Ai chịu trách nhiệm quyết định? |
| Moment | Khi nào/cadence nào phải quyết định? |
| Outcome | Kết quả kinh doanh cần thay đổi? |
| Question | Điều gì cần biết để chọn hành động? |
| KPI | Outcome được đo bằng chỉ số nào? |
| Driver | Các nguyên nhân đóng góp MECE là gì? |
| Threshold | Khi nào đủ material để hành động? |
| Entity | Booking/customer/campaign/SKU/branch nào bị ảnh hưởng? |
| Action | Playbook và owner cụ thể? |
| Feedback | Cách biết hành động có hiệu quả? |

## 2. KPI hierarchy

- **Outcome KPI:** đo kết quả cuối cùng, thường lagging.
- **Driver KPI:** giải thích outcome, có thể tác động.
- **Guardrail KPI:** ngăn tối ưu cục bộ gây hại domain khác.
- **Diagnostic measure:** dùng phân tích, không nhất thiết là KPI.
- **Operational signal:** event/exception cần xử lý.

Không biến mọi measure thành KPI. KPI phải có target, owner và action.

## 3. MECE và driver tree

- Driver không overlap trên cùng grain/time/scope.
- Tổng đóng góp phải reconcile với outcome hoặc ghi rõ residual/unexplained.
- Tách volume, rate, mix, price, cost, timing và data-quality effects.
- Kiểm tra Simpson’s paradox khi aggregate theo branch/channel/customer mix.
- Causal language chỉ dùng khi có experiment/quasi-experiment phù hợp.

## 4. Variance decomposition

Mỗi outcome change phải có comparator: target, prior period, same period, forecast hoặc control group. Bridge ưu tiên theo material contribution, không theo danh sách dimension cố định.

## 5. Framework theo bài toán

| Bài toán | Method ưu tiên | Không nên làm |
|---|---|---|
| Booking conversion | Funnel + SLA + capacity + cohort by booking source | Gộp booking và service/order date |
| AR | Aging + Pareto debtor + movement bridge + collection queue | Chỉ hiển thị tổng nợ |
| Inventory | Movement/balance + ABC/Pareto + demand/lead-time exception | Dùng daily table như event truth |
| Marketing | Funnel + attribution version + unit economics + incrementality khi có | Đồng nhất platform conversion với paid order |
| Customer | Cohort + RFM + lifecycle + margin-based value | Churn/CLV heuristic không version |
| Loyalty | Ledger/tier cohort + redemption economics | Chỉ đo số điểm phát hành |
| CSKH | Queue/SLA/state transition + Pareto reason | Đo agent bằng volume mà bỏ complexity |

## 6. Metric contract minimum

ID/version; business definition; decision; owner; formula; numerator/denominator grain; unit/currency; event date/timezone; inclusion/exclusion; valid dimensions; late/restatement; source/mart; DQ/reconcile; target/threshold; action; security; status/effective date.
