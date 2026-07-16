# Executive Decision Dashboard

## Vai trò và nguyên tắc

Persona: Executive/Business Unit Head. Dashboard phục vụ weekly/monthly review và quyết định phân bổ nguồn lực. Chỉ reference certified domain metric; không tính lại công thức cross-domain trong dashboard.

## Outcome architecture

```mermaid
flowchart TD
    G["Profitable & durable growth"] --> P["Profitability"]
    G --> C["Customer durability"]
    G --> O["Operational reliability"]
    G --> W["Working-capital risk"]
    P --> P1["Revenue/margin"]
    P --> P2["Marketing profitability"]
    C --> C1["Retention/reactivation"]
    C --> C2["Historical customer value"]
    O --> O1["Booking→paid conversion"]
    O --> O2["SLA/capacity"]
    W --> W1["Overdue AR"]
    W --> W2["OOS/overstock"]
```

## Pages

- Executive Outcomes: target/variance/confidence/freshness and 3–5 material alerts.
- Variance Drivers: contribution bridge, not 30 KPI cards.
- Customer/Operations/Finance/Marketing/Capital tabs: link to certified domain product.
- Risk & Actions: decision, accountable owner, due date, expected/actual impact.
- Trust: data freshness, reconciliation status, metric version, open material limitation.

```text
┌ Period / Org scope / Metric certification / Freshness ┐
├ Net margin* ┬ Retention* ┬ Booking→Paid* ┬ Capital risk* ┤
├ Outcome variance bridge and top material drivers ───────┤
├ Domain risk matrix: impact × urgency × confidence ──────┤
├ Decisions/actions: owner | due | expected | status | result ┤
└ Data/metric caveats and unexplained residual ────────────┘
```

## Anti-patterns bị cấm

KPI wall; traffic-light không có target rationale; executive formula khác domain; average-of-average; mix-shift ignored; dashboard drill trực tiếp raw/PII; recommendation không owner; causal claim từ correlation.

## Acceptance

Mỗi alert phải drill được tới driver/domain, metric version và action. Executive có thể hoàn thành business review với ≤5 material decisions; action closure được đo bằng `MET-EXE-005`. Nếu một domain metric draft/blocker, hiển thị “Not certified” thay vì số ước đoán.
