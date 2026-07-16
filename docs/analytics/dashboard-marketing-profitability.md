# Dashboard Marketing Profitability

## Decision product

- Persona: Marketing Manager, Performance Lead, Sales/Finance partners.
- Moment: daily pacing/tracking; weekly budget allocation; monthly profitability review.
- Objective: phân bổ ngân sách theo business outcome và profit, không chỉ platform conversion/ROAS.
- Sources: Google/Facebook/TikTok Ads, Pancake, governed identity/linkage, ERP order/payment/cost.
- Marts: `MART-010..012`.

## Funnel

`Impression → Click → Lead → Qualified Lead* → Booking → Show/Service → Order → Paid → Revenue → Gross/Net Margin`.

Mỗi stage có eligible cohort, event time, identity/linkage completeness và drop-off. Platform-reported conversion hiển thị riêng với reconciled business outcome.

## Pages

1. Spend & Delivery: pacing, spend, CTR/CPC, currency/freshness.
2. Full Funnel: volume/rate/drop-off by campaign/channel/segment.
3. Profitability: ROAS vs gross/net margin; high-ROAS low-margin quadrant.
4. Attribution: model/window/version, multi-touch contribution, unattributed/unmapped.
5. Root-cause: creative/audience → lead quality → operation → sales/payment → cost/mix.
6. Budget Action: increase/hold/reduce/test with confidence/constraint.

```text
┌ Date/reporting timezone | Attribution model/window | Currency/FX ┐
├ Spend* ┬ Leads* ┬ Paid outcomes* ┬ ROAS* ┬ Net margin* ┤
├ Full funnel + drop-off ───────────┬ ROAS vs Margin quadrant ────┤
├ Driver bridge: volume/rate/mix/cost/refund/unmapped ────────────┤
├ Campaign action table: recommendation | evidence | confidence ──┤
└ Mapping/tracking completeness + platform/business reconciliation ┘
```

## Recommendation discipline

Không tự động tăng ngân sách chỉ vì ROAS cao. Recommendation nêu metric version, margin basis, attribution limitations, sample/materiality, capacity/stock guardrails, owner, review date và expected outcome. Causal “hiệu quả tăng thêm” chỉ khi có experiment/control phù hợp.

## Success

Giảm spend unmapped, giảm time-to-budget-decision, tăng share spend có margin positive trong approved scope, cải thiện lead→paid; không dùng dashboard view count làm business outcome.
