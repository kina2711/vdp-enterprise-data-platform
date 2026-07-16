# BPMN-like — Booking Operations

## 1. Process

```mermaid
flowchart TD
    subgraph SRC["Pool: Synthetic Booking Source"]
      A(("Booking request")) --> B["Create booking"]
      B --> C{"Change before appointment?"}
      C -->|Reschedule| D["Update appointment"]
      C -->|Cancel| E["Record cancellation"]
      C -->|No| F["Await appointment"]
    end
    subgraph OPS["Pool: Operations"]
      G["Review/confirm booking"] --> H{"Arrives?"}
      H -->|Yes| I["Check-in"] --> J["Start/complete service"]
      H -->|No| K{"Cancelled or no-show?"}
      K --> L["Classify reason and action"]
    end
    subgraph DP["Pool: Data Platform"]
      M["Capture immutable changes"] --> N["Validate/dedupe/order"]
      N --> O["Resolve identity/roles"]
      O --> P["Build event + accumulating state"]
      P --> Q{"Critical DQ/reconcile pass?"}
      Q -->|No| R["Quarantine/incident/LKG"]
      Q -->|Yes| S["Publish KPI/exception queue"]
      S --> T["Operations action and audit"]
    end
    B -.-> M
    D -.-> M
    E -.-> M
    F --> G
    G -.-> M
    I -.-> M
    J -.-> M
    L -.-> M
```

## 2. Business controls

- Source update/cancel captured regardless original create date.
- State transitions mapped by version; invalid transitions quarantined.
- Event ordering uses source sequence/version before event time when authoritative.
- Appointment/check-in/service dates separate.
- Unresolved identity/role remains visible.
- No-show definition and grace window require owner approval.
- Publishing requires freshness, DQ and event→state reconciliation.

## 3. SLA clocks candidate

Create→confirm, appointment→check-in deviation, check-in→service start, service start→complete, exception→action. Exact clock start/stop/pause, timezone, exclusions and threshold are `BLOCKED_BY_OWNER`.

## 4. Alternate/recovery paths

Duplicate/out-of-order, old cancellation, reopened booking, multiple check-ins, source delete, source outage, connector restart, DQ fail, identity collision and BI stale. Each has test/use case mapping.

