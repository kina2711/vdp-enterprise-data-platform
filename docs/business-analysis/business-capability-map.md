# Business Capability Map

## 1. Value streams

```mermaid
flowchart LR
    A["Acquire: Ads/Lead"] --> B["Engage: Contact/Booking"]
    B --> C["Serve: Check-in/Service"]
    C --> D["Monetize: Order/Payment/Cash-in"]
    D --> E["Fulfil: Inventory/Entitlement"]
    E --> F["Retain: Loyalty/Support/Renewal"]
    G["Enable: Workforce/Finance/Governance/DataOps"] -.-> B
    G -.-> D
    G -.-> F
```

## 2. Capability hierarchy

| L1 | L2 capabilities | Decisions enabled | Data products |
|---|---|---|---|
| Customer Growth | campaign, touchpoint, lead, conversion, attribution | budget/channel/lead quality | marketing funnel |
| Booking Operations | appointment, confirm, reschedule/cancel, arrival, SLA/capacity | schedule/exception/staff action | booking operations |
| Service Delivery | check-in, service execution, employee allocation | bottleneck/productivity/quality | service operations |
| Commerce | order/line, price/discount, return, promotion | sales/product/channel | sales economic lines |
| Finance | payment, cash-in, receivable, COGS/cost/margin, close | collection/profitability/restatement | payment/cash-in, finance |
| Product/Entitlement | product/service/voucher/E-code/service-card | mapping/liability/renewal | product/loyalty |
| Inventory/Supply | movement/position/count/purchase/consignment | replenish/aging/ownership | inventory position |
| Customer/Loyalty | identity, lifecycle, cohort/RFM, tier/points/card | care/retention/loyalty | customer identity/loyalty |
| Customer Support | conversation/ticket/SLA/reason | queue/root cause/recovery | support analytics |
| Workforce | employee/org/shift/attendance/allocation/target | capacity/performance | workforce |
| Data Management | contract/model/DQ/lineage/access/retention | trust/impact/compliance-like controls | governance metadata |
| Platform Operations | ingest/orchestrate/query/serve/observe/recover | freshness/reliability/cost | DataOps evidence |

## 3. MVP scope

Booking Operations vertical slice proves customer source identity, booking lifecycle, old cancellation, check-in, service execution linkage, governed KPI, exception/action, synthetic CDC, reconciliation, access and recovery. Sale/payment linkage is included only to test downstream journey where rules are approved; cash-in/allocation remains blocked if Finance has not confirmed.

## 4. Capability maturity labels

`discovered → specified → governed → implemented → proven → adopted`. Phase 8 reaches `specified` for Booking and requirement-level discovery for other domains; it does not imply implementation/adoption.

