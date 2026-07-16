# Dashboard Inventory & E-commerce

## Decision product

- Persona: Inventory Manager, Warehouse Manager, E-commerce Operations, Procurement.
- Moment: replenishment/transfer review hằng ngày; intraday OOS/transfer exception.
- Objective: giảm OOS và overstock đồng thời bảo vệ working capital/service level.
- Marts: `MART-007..009`.
- Blockers: available-stock, negative stock, valuation, slow-moving, ROP/safety-stock/lead-time.

## Pages

| Page | Decision |
|---|---|
| Health Overview | Ưu tiên OOS/overstock/slow/variance material |
| OOS Diagnostics | Demand spike, lead time, transfer, reservation hoặc data issue? |
| Overstock/Slow | Markdown, transfer, stop/reduce PO hay assortment review? |
| Movement/Transfer | Xử lý one-sided/late transfer và adjustment |
| Replenishment Queue | Review suggested reorder; không auto-order |
| SKU/Location Detail | Movement timeline, checkpoint, policy/version |

```text
┌ As-of / freshness / valuation version / branch-location scope ┐
├ On-hand ┬ Available* ┬ OOS* ┬ Overstock value* ┬ Slow value* ┤
├ Inventory health quadrant (availability × coverage) ──────────┤
├ OOS driver contribution ─────┬ Overstock/slow Pareto ─────────┤
├ Transfer & reconciliation exceptions ─────────────────────────┤
├ Action queue: SKU-location | risk | reason | qty/value | owner ┤
└ Action result / supplier or transfer lead-time feedback ──────┘
```

## Diagnostic rules

Check source/checkpoint/movement/UOM before business diagnosis. Separate consignment ownership; product/service; on-hand vs available; temporary transfer lag vs real shortage. Use ABC/Pareto and materiality, not alert every SKU.

## Success/UAT

Roll-forward reconciliation, one-sided transfer alert, late movement restatement, negative-stock policy, OOS boundary, missing lead time và RLS/cost restriction. Success: lower OOS/overstock exception aging and fewer emergency transfers while maintaining service level.
