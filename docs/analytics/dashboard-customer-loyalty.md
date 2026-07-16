# Dashboard Customer & Loyalty

## Decision product

- Persona: Customer/CRM Owner, Loyalty Manager, CSKH/Marketing care team.
- Moment: weekly segment/action review; monthly cohort/program review.
- Objective: tăng repeat/retention và historical contribution value với chi phí loyalty/care hợp lý.
- Marts: `MART-013..016`; identity ledger/conformed customer là prerequisite.

## Pages

| Page | Câu hỏi và action |
|---|---|
| Customer Base | New/active/returning mix thay đổi thế nào? |
| Cohort | Cohort/channel/branch/product nào giữ chân tốt/xấu? |
| RFM/Lifecycle | Segment nào cần nurture, VIP care, win-back hay suppress? |
| Churn/Reactivation | Driver quan sát nào và opportunity value? |
| Historical CLV | Giá trị/margin actual theo horizon; không predicted heuristic |
| Loyalty | Earn/burn/expire, tier migration, redemption và program cost/effect |
| Action Segments | Customer list theo purpose/RLS, reason, next-best approved playbook |

```text
┌ As-of | Identity version | Cohort anchor | Activity/churn rule version ┐
├ New* ┬ Active* ┬ Repeat* ┬ Retention* ┬ Historical CLV* ┤
├ Cohort retention heatmap ────────┬ RFM/lifecycle matrix ───────────┤
├ Churn/reactivation drivers ──────┬ Tier/redemption economics ─────┤
├ Action segments: reason/value/confidence/consent/owner/expiry ─────┤
└ Outcome feedback: contacted/converted/retained/margin/opt-out ─────┘
```

## Guardrails

Phone không là customer key; merge/unmerge version trong lineage. Consent/purpose/opt-out áp dụng action export. Tier effective date, point liability, reward cost và refund/return ảnh hưởng value phải được xử lý. “Churn risk” trong scope hiện tại là rule mô tả được owner duyệt, không phải ML prediction.

## Analytical methods

Cohort, RFM, Pareto value, lifecycle funnel, survival-style descriptive curve khi phù hợp, matched cohort/experiment chỉ khi đủ design. Tránh so retention giữa segment có tenure/mix khác mà không normalize.

## Success/UAT

Identity collision, late return, cohort boundary, tier change/expiry, action dedup/consent và RLS. Success: action closure, reactivation/retention lift với approved comparison, margin after care/program cost và giảm unsafe customer merge.
