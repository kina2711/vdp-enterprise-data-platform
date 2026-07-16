# Thiết kế vùng AI/ML-ready

## 1. Phạm vi

Phase 5 chỉ chuẩn bị curated/feature-ready dataset; không xây, train hoặc deploy model ML. Dataset phải tái lập, point-in-time đúng, không chứa real data và không làm semantic mart phụ thuộc ngược.

## 2. Dataset contracts đề xuất

| Dataset | Observation grain | Features hợp lệ | Label candidate | Cảnh báo |
|---|---|---|---|---|
| `ml_customer__churn_observation` | customer + observation date | prior booking/purchase/service/support/loyalty windows | no valid activity trong future horizon | Ngưỡng churn cần owner; tránh future tier/merge leakage |
| `ml_customer__value_observation` | customer + observation date | historical signed revenue/margin/frequency | future realized contribution | Cost completeness/identity restatement |
| `ml_booking__no_show_observation` | booking tại prediction cutoff | prior behavior, slot/service/branch load | arrived/not arrived | Không dùng status cập nhật sau cutoff |
| `ml_inventory__demand_observation` | item-location-date | prior movement, price/promo/calendar | future demand quantity | Stockout censoring; transfer ≠ demand |
| `ml_marketing__conversion_observation` | lead/touchpoint + cutoff | prior touch/channel/context | eligible booking/order | Attribution không phải causal truth |

## 3. Point-in-time correctness

Feature chỉ dùng record có `valid_time <= observation_at` và `recorded_at <= dataset_build_as_of` theo policy. Identity merge biết sau observation không được back-propagate vào training vintage nếu mục tiêu là mô phỏng quyết định lúc đó; cần dataset version cho “knowledge-as-of”.

## 4. Versioning và lineage

Mỗi build ghi dataset version, code commit, source snapshot IDs, feature definitions, observation/label horizon, identity policy version, metric/cost rule version, seed/scenario, row count và DQ result. Split theo time/entity để tránh cùng customer xuất hiện sai giữa train/test khi use case yêu cầu.

## 5. Privacy và fairness

Raw PII/biometric bị loại. Sensitive attribute chỉ dùng khi lawful/governed để audit fairness, không mặc định làm feature. K-anonymity/minimum cohort, retention, access và export được Phase 6 chốt. Synthetic generator phải tạo scenario đa dạng nhưng không sao chép phân bố định danh thật.

## 6. Không được gọi là feature store

Versioned Iceberg curated tables đủ cho offline research. Chỉ thêm feature store khi có online inference, reuse/latency/freshness requirement và ownership rõ. Tránh vận hành component không tạo giá trị trong scope hiện tại.

