# Driver Trees theo domain

## 1. Booking/Operations

```mermaid
flowchart LR
    O["Booking→Paid conversion"] --> A["Booking→Confirmed"]
    O --> B["Confirmed→Show-up"]
    O --> C["Show-up→Service"]
    O --> D["Service→Order"]
    O --> E["Order→Paid"]
    A --> A1["Lead quality"]
    A --> A2["Response time/contactability"]
    B --> B1["Reminder/deposit"]
    B --> B2["No-show/late cancel"]
    C --> C1["Capacity/wait time"]
    C --> C2["Branch/service availability"]
    D --> D1["Need/offer/product mix"]
    D --> D2["Employee/process"]
    E --> E1["Payment method/status"]
    E --> E2["Receivable/exception"]
```

Guardrails: service quality/SLA, cancellation, refund, employee allocation fairness, freshness và identity-linkage completeness.

## 2. Finance

```mermaid
flowchart LR
    NM["Net margin"] --> R["Recognized revenue"]
    NM --> C["COGS"]
    NM --> M["Marketing cost"]
    NM --> O["Operating cost allocation"]
    R --> V["Valid volume"]
    R --> P["Price/mix/discount"]
    R --> X["Refund/return/internal exclusion"]
    C --> Q["Quantity/product mix"]
    C --> U["Unit cost/method/period"]
    O --> A["Allocation basis/version"]
```

AR tree: open balance = opening + new receivable − collection − credit/refund ± adjustment; overdue risk = exposure × aging × concentration × collection likelihood. Đây là accounting bridge đề xuất, phải Finance phê duyệt.

## 3. Inventory

```mermaid
flowchart LR
    H["Inventory health"] --> OOS["Out-of-stock"]
    H --> OS["Overstock"]
    H --> SM["Slow-moving"]
    H --> IV["Inventory variance"]
    OOS --> D1["Demand spike/forecast error"]
    OOS --> L1["Supplier lead time"]
    OOS --> T1["Transfer/replenishment delay"]
    OOS --> Q1["Data/UOM/reservation issue"]
    OS --> D2["Demand drop"]
    OS --> P2["PO/ROP/safety stock"]
    SM --> M2["Assortment/price/promotion"]
    IV --> V1["One-sided transfer"]
    IV --> V2["Adjustment/count/process"]
```

Guardrails: negative-stock policy, consignment ownership, product/service distinction, cost valuation và data freshness.

## 4. Marketing profitability

```mermaid
flowchart LR
    ROI["Marketing profit/ROI"] --> S["Spend"]
    ROI --> F["Attributed business outcomes"]
    ROI --> GM["Contribution margin"]
    F --> I["Impressions"]
    F --> CTR["Click-through rate"]
    F --> LCR["Click→Lead"]
    F --> BCR["Lead→Booking"]
    F --> SCR["Booking→Show/Service"]
    F --> PCR["Service/Order→Paid"]
    GM --> MIX["Product/customer/channel mix"]
    GM --> COGS["COGS/refund/discount"]
    GM --> OP["Operating-cost allocation"]
```

High ROAS nhưng net margin thấp có thể do product mix margin thấp, refund/discount, COGS cao, operating cost, attribution over-credit hoặc spend/currency mismatch.

## 5. Customer/Loyalty

```mermaid
flowchart LR
    CLV["Historical customer contribution value"] --> A["Acquisition quality/CAC"]
    CLV --> F["Purchase frequency"]
    CLV --> AOV["Order value"]
    CLV --> GM["Contribution margin"]
    CLV --> T["Active lifetime/retention"]
    T --> R["Repeat rate"]
    T --> C["Churn/reactivation"]
    T --> L["Loyalty effect"]
    L --> E["Earn/burn/redemption"]
    L --> TI["Tier migration/benefits"]
    L --> PC["Program/reward cost"]
```

Không gắn predicted CLV/churn vào cây production trong scope hiện tại; chỉ future feature-ready requirements.

## 6. Customer Support

```mermaid
flowchart LR
    SLA["SLA/Resolution outcome"] --> V["Incoming volume/mix"]
    SLA --> C["Available capacity/skill"]
    SLA --> Q["Queue prioritization"]
    SLA --> P["Process/system dependency"]
    SLA --> R["Resolution quality/reopen"]
    V --> CH["Channel/reason/product"]
    C --> AG["Agent/team/shift"]
    P --> DEP["Waiting customer/other team/system"]
```

## 7. Executive

Executive outcome không cộng cơ học mọi KPI. Cây gồm profitable growth, customer durability, operational reliability và working-capital risk; mỗi node chỉ reference certified domain metric và drill về domain product, không copy formula.

## 8. Quy tắc chẩn đoán

1. Xác nhận freshness/DQ trước khi phân tích business.
2. Xác nhận comparator và materiality.
3. Phân rã volume/rate/mix/price/cost/time.
4. Xếp driver theo contribution và confidence.
5. Drill entity, kiểm tra concentration/Pareto.
6. Gắn action owner/playbook; ghi “unexplained residual”.
