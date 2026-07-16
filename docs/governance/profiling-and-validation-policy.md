# Chính sách Profiling và Validation

## 1. Hai phạm vi tách biệt

- **Reference structural analysis:** chỉ schema/type/null/cardinality/relationship hypothesis từ catalog đã sanitize; không đọc/hiển thị row hoặc distinct sensitive value.
- **Runtime synthetic profiling:** full profiling trên dữ liệu do generator độc lập tạo, dùng để thiết lập expected distributions và test anomaly.

## 2. Profiling stages

| Stage | Mục đích | Output được phép |
|---|---|---|
| Design | đoán type/key/grain từ structural evidence | aggregate count/rate/hash, confidence |
| Contract onboarding | xác nhận schema/key/null/enum/time | profile summary, no raw samples |
| Baseline | tạo expected synthetic distribution | versioned quantiles/rates/category counts đã synthetic |
| Continuous | phát hiện drift/anomaly | deltas/score/status; row locator tokenized |
| Incident | khoanh vùng root cause | restricted evidence bundle, redacted |

## 3. Profile metrics

Row count, distinct/null rate, min/max/quantile cho synthetic numeric/time, regex/type validity, referential match, freshness/lag, duplicate rate, distribution divergence, category drift, SCD overlap, event lateness và ledger balance.

Không persist top values hoặc samples cho restricted fields. HMAC token frequency chỉ khi purpose được duyệt; salt/key không trong repo.

## 4. Drift classification

- Schema drift: columns/type/nullability/key.
- Volume drift: row/change rate theo seasonality.
- Distribution drift: numeric/category/time pattern.
- Relationship drift: FK match/cardinality.
- Semantic drift: status/unit/timezone/rule meaning thay đổi.
- Privacy drift: field mới chứa sensitive pattern/classification mismatch.

Semantic/privacy drift không thể giải quyết chỉ bằng threshold thống kê; cần owner review.

## 5. Baseline rules

Baseline gắn generator scenario/seed/scale/date range/contract version. Không dùng một ngày hoặc một sample nhỏ làm production threshold. Expected seasonality, promotion spike, month-end và invalid scenario được tách; anomaly không tự đồng nghĩa lỗi.

## 6. Validation order

Schema/contract → key/integrity → lifecycle/business rule → reconciliation → distribution/anomaly → semantic parity → privacy/access. Fail ở lớp trước có thể làm các anomaly sau mất ý nghĩa.

## 7. Tool choice

dbt tests cho model, Python cho generator/API/state/complex reconciliation. Soda chỉ POC nếu operational scan declarative giảm đáng kể code/toil; không chạy Soda và dbt trùng cùng rule mà không có owner/evidence. GX vẫn ngoài baseline.

