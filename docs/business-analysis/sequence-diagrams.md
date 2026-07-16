# Sequence Diagrams

## 1. Booking CDC → publish

```mermaid
sequenceDiagram
    participant S as Synthetic MySQL
    participant D as Debezium/Connect
    participant K as Kafka/Registry
    participant R as Raw Iceberg
    participant A as Airflow/dbt
    participant Q as DQ/Reconciliation
    participant B as Semantic/BI
    S->>D: committed booking change + binlog position
    D->>K: versioned event (at-least-once)
    K->>R: sink raw envelope + offset
    A->>R: read bounded changes
    A->>A: event fact + accumulating state
    A->>Q: controls + source/model versions
    alt critical pass
      Q->>B: atomic publish marker + data-as-of
    else fail
      Q-->>A: quarantine/incident; keep safe LKG
    end
```

## 2. Late cancellation

```mermaid
sequenceDiagram
    participant O as Operations Source
    participant P as Pipeline
    participant M as Booking Models
    participant Q as DQ/Reconcile
    participant BI as Dashboard
    O->>P: cancel older booking today
    P->>M: append cancellation event
    M->>M: restate booking state and affected partitions
    M->>Q: before/after control totals
    Q->>BI: new publish version or block
    Note over BI: Original history remains; time roles explicit
```

## 3. Identity ambiguity and stewardship

```mermaid
sequenceDiagram
    participant P as Source Party Record
    participant I as Identity Resolution
    participant W as Steward Workflow
    participant X as Crosswalk/Marts
    P->>I: namespaced ID + restricted evidence
    I->>I: candidate/conflict policy
    alt strong approved deterministic evidence
      I->>X: effective mapping + decision version
    else phone-only or ambiguous
      I->>W: review queue + redacted evidence
      W->>X: match/non-match/merge/unmerge decision
      X->>X: impacted restatement + audit
    end
```

## 4. Dashboard diagnosis/action

```mermaid
sequenceDiagram
    participant U as Operations User
    participant BI as Superset/Power BI
    participant S as Semantic Layer
    participant M as Mart/Exception Queue
    participant A as Action Workflow
    U->>BI: open outcome KPI/filter
    BI->>S: governed metric query + persona
    S->>M: numerator/denominator/driver/detail
    M-->>BI: metric + quality + data-as-of + exceptions
    U->>BI: drill anomaly→driver→exception
    U->>A: assign/close recommended action
    A-->>M: analytical action status/outcome (MVP)
```

## 5. Breaking contract change

```mermaid
sequenceDiagram
    participant P as Producer
    participant C as Contract CI
    participant O as Consumer Owners
    participant T as Test-reference
    participant R as Release
    P->>C: proposed schema/semantic diff
    C->>C: compatibility + impact lineage
    alt compatible
      C->>T: producer/consumer/synthetic tests
    else breaking
      C->>O: migration/deprecation/approval required
      O->>T: dual-version + parity acceptance
    end
    T->>R: evidence + same artifact digest
```

