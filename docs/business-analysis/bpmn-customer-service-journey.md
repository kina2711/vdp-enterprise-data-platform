# BPMN-like — Customer Service Journey End-to-End

## 1. Scope

Từ marketing/lead đến booking, service, commerce, payment, entitlement và retention. Diagram mô tả future process của hệ thống mới, không phải quy trình production được xác nhận của reference estate.

```mermaid
flowchart LR
    subgraph C["Pool: Customer"]
      C0(("Start")) --> C1["Interact / submit lead"]
      C2["Accept or change booking"]
      C3["Arrive / check-in"]
      C4["Receive service/product"]
      C5["Pay / receive entitlement"]
      C6["Return / seek support / repeat"] --> CE(("End/continue lifecycle"))
    end
    subgraph M["Lane: Marketing / CSKH"]
      M1["Capture consented touchpoint/lead"] --> M2{"Eligible/qualified?"}
      M2 -->|No| M3["Nurture/close reason"]
      M2 -->|Yes| M4["Create/assist booking"]
    end
    subgraph O["Lane: Operations"]
      O1["Confirm/reschedule/cancel"] --> O2{"Customer arrives?"}
      O2 -->|No| O3["No-show/cancel action"]
      O2 -->|Yes| O4["Check-in and execute service"]
    end
    subgraph S["Lane: Sales / Service"]
      S1["Create order/line"] --> S2{"Return/cancel?"}
      S2 -->|Yes| S3["Link reversal to original"]
      S2 -->|No| S4["Fulfil product/service"]
    end
    subgraph F["Lane: Finance / Inventory / Loyalty"]
      F1["Post payment/cash-in allocation"] --> F2["Move inventory / issue entitlement"]
      F2 --> F3["Post points/tier/card consumption"]
    end
    subgraph D["Lane: Data Platform"]
      D1["Capture events/contracts"] --> D2["Identity + canonical facts"]
      D2 --> D3["DQ/reconcile/publish"]
      D3 --> D4["Diagnose exception/action"]
    end
    C1 --> M1
    M4 --> C2 --> O1
    O4 --> C3 --> C4 --> S1
    S3 --> F1
    S4 --> F1
    F3 --> C5 --> C6
    M1 -.-> D1
    O1 -.-> D1
    O4 -.-> D1
    S1 -.-> D1
    F1 -.-> D1
    D4 -.-> M3
    D4 -.-> O3
```

## 2. Gateways/exceptions

Unqualified lead; booking reschedule/cancel; no-show; check-in without match; service without booking; sale without booking; partial return; payment unallocated; service-card transfer/expiry; identity collision; source/API incomplete; DQ blocks publish. Each becomes explicit state/exception, not silently filtered.

## 3. Data objects/messages

Lead/touchpoint event, booking lifecycle, check-in, service execution, sale/return line, payment/allocation, inventory movement, entitlement/consumption, loyalty transaction, identity evidence, DQ/publish marker and action exception.

## 4. Decision boundary

Data platform recommends/prioritizes actions; business role remains accountable. No automatic customer contact, budget move, payment posting or stock reorder in current scope.

