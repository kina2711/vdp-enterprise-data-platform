# Dashboard Finance — AR, Cash, Revenue và Margin

## Decision product

- Persona: Finance Manager, accountant, collector, Business Unit Head.
- Moment: collection hằng ngày; close/reforecast tháng.
- Objective: giảm overdue exposure, reconcile order/payment/revenue và ưu tiên profitable activity.
- Marts: `MART-004`, `MART-005`, `MART-006`.
- Blockers: payment inclusion, refund/reversal, recognition, aging, COGS và operating-cost allocation.

## Questions và driver

- Công nợ mở/quá hạn thay đổi do opening, new receivable, collection, refund/credit hay adjustment?
- Debtor nào tạo 80% exposure và action/owner là ai?
- Revenue khác cash-in vì timing, receivable, refund hay classification?
- Margin giảm do volume, price/discount, mix, refund, COGS hay allocated cost?
- Residual/unallocated/unreconciled bao nhiêu?

## Pages

1. Finance Overview: certified revenue/cash/AR/margin, target, freshness, close status.
2. AR Aging & Pareto: aging buckets, concentration, movement bridge, collector queue.
3. Cash/Revenue Bridge: order→payment→cash→recognized revenue with period timing.
4. Margin Diagnostics: price-volume-mix-cost-refund bridge; branch/product/channel.
5. Reconciliation Exceptions: unlinked payment/refund, unallocated cost, period mismatch.
6. Debtor/Transaction Detail: restricted timeline and action history.

```text
┌ Accounting period | Cash date | As-of | Currency/FX | Close status ┐
├ Revenue* ┬ Cash-in* ┬ Open AR* ┬ Overdue* ┬ Gross/Net Margin* ┤
├ AR roll-forward bridge ───────────┬ Aging Pareto & concentration ┤
├ Revenue↔Cash timing bridge ───────┬ Margin driver waterfall ─────┤
├ Exception queue: debtor/document/reason/value/owner/due/action ───┤
└ Reconciliation residual + freshness + policy/model versions ─────┘
```

## Controls

Currency original/converted, accounting vs cash dates, signed refunds, internal cross-brand exclusions, unallocated buckets visible. Không publish net margin nếu component versions khác nhau. RLS by entity/branch; financial/customer detail restricted.

## Success

Giảm days-to-reconcile, overdue exception aging, manual spreadsheet reconciliation và unexplained residual; tăng action closure/collection within approved policy. Không khẳng định DSO/DPO nếu scope/source chưa được Finance phê duyệt.
