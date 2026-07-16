# Metric Validation và Reconciliation

## 1. Bốn lớp xác nhận

1. **Semantic correctness:** formula, grain, time, filter, dimension compatibility.
2. **Data correctness:** uniqueness, completeness, relationships, accepted values, late/delete handling.
3. **Financial/operational reconciliation:** control totals và bridge giải thích chênh lệch.
4. **Decision correctness:** UAT chứng minh metric dẫn tới đúng entity/action, không chỉ ra đúng số.

## 2. Control total hierarchy

`Source authority → Bronze envelope → Silver canonical → Fact/Dimension → Analytical mart → Semantic metric → Superset/Power BI visual`.

Mỗi bước lưu numerator, denominator, record/entity counts, amount/quantity totals, excluded/unmapped/unallocated/quarantined buckets và version. Không dùng “difference = 0” nếu source semantics khác; tolerance phải do owner phê duyệt và residual được giải thích.

## 3. Reconciliation packs

| Domain | Bắt buộc |
|---|---|
| Booking | Event count, unique booking, valid transition, stage cohort, orphan linkage |
| Finance | Order line→header; payment/refund ledger; accounting period; COGS/unallocated; AR roll-forward |
| Inventory | Opening + movement = closing; transfer pair; UOM; checkpoint/source variance |
| Marketing | Platform spend/impression/click; mapped/unmapped; lead dedup; attribution credits; business outcome |
| Customer | Source party→identity decision→customer; cohort membership; late return/refund effect |
| Loyalty | Earn/burn/expire/adjust ledger→balance; tier no-overlap; program cost |
| CSKH | Ticket state history→current; SLA clock; reopen/pause; backlog as-of |

## 4. Golden synthetic scenarios

Scenario pack phải có happy, boundary, duplicate, late, out-of-order, delete/tombstone, refund/return, partial payment, identity collision, one-sided transfer, tier boundary, campaign unmapped và stale dashboard. Expected results do BA/owner lập trước implementation.

## 5. Late data và restatement

Metric contract nêu late window, partition restatement, close/freeze policy và consumer notification. As-of/cohort/accounting metrics không được silently rewrite ngoài policy. Dashboard hiển thị last restated và confidence/freshness khi material.

## 6. Dimension compatibility

Một metric chỉ slice bởi dimensions có quan hệ hợp lệ ở grain. Many-to-many allocation phải dùng governed bridge. Nếu dimension không compatible, semantic layer chặn hoặc ghi `not_applicable`; không để BI join tùy ý.

## 7. Dual-BI parity

Golden query chạy trên reference semantic, Superset dataset metric và Power BI measure. Tolerance đề xuất: exact cho count/flags; decimal tolerance theo currency/rounding; cùng filter/date/RLS context. Mismatch chặn certification.

## 8. Certification evidence

Metric version, source/mart versions, synthetic seed, test run, reconciliation totals/residual, owner sign-off, freshness/access result, Superset/Power BI parity và known limitations.
