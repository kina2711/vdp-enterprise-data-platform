# Framework Anomaly, Root Cause và Action

## 1. Anomaly không phải root cause

Anomaly là quan sát lệch baseline/target đủ material. Driver analysis tìm yếu tố đóng góp. Root cause chỉ được xác nhận khi có process evidence, controlled comparison hoặc causal method phù hợp. Dashboard phải ghi confidence: `data_issue`, `observed_association`, `strong_contributor`, `validated_process_cause`, `causal_evidence`.

## 2. Detection hierarchy

1. Data/platform anomaly: stale, schema, missing, duplicate, reconciliation.
2. Business threshold: breach policy/target.
3. Statistical baseline: rolling/seasonal expected range.
4. Peer/mix-adjusted: branch/channel/cohort comparator.
5. Multivariate/advanced: chỉ khi interpretable và có monitoring; không cần ML model trong scope.

Không tạo alert statistical nếu business impact dưới materiality.

## 3. Alert contract

`alert_id`, metric/version, entity/scope, observed/expected/variance, material impact, detected_at, freshness/DQ state, top contributors/confidence, owner, playbook, due/SLA, dedup key, status và outcome.

## 4. Diagnostic flow

```mermaid
flowchart TD
    A["Metric variance"] --> Q{"Data fresh và reconciled?"}
    Q -- No --> D["DQ/Platform incident"]
    Q -- Yes --> M{"Material và actionable?"}
    M -- No --> N["Observe; no alert"]
    M -- Yes --> C["Decompose volume/rate/mix/price/cost/time"]
    C --> P["Rank contribution + confidence"]
    P --> E["Identify affected entities"]
    E --> H["Select playbook/owner"]
    H --> F["Track action and outcome"]
```

## 5. Prioritization

`Priority Score = Material Impact × Urgency × Confidence × Actionability`, có caps theo severity. Không để high volume tạo high priority nếu impact nhỏ hoặc không có action.

## 6. Action workflow

`Proposed → Accepted → In Progress → Blocked → Completed → Outcome Measured → Closed/Iterate`.

Action có entity scope, reason/driver, evidence link, expected impact, owner, due date, approval, privacy/consent, idempotency key và expiry. Reverse activation ra CRM/Vita/N8N chỉ sau contract/security approval; không rebuild full-history outbox.

## 7. Playbook examples

| Signal | Candidate action | Guardrail |
|---|---|---|
| Booking SLA risk | Reassign performer/slot; contact customer | Allocation/state policy |
| High overdue AR | Collector priority/contact/escalate | Credit/legal/customer policy |
| OOS high-value SKU | Transfer/reorder/substitute | ROP/available/consignment |
| ROAS high margin low | Hold scale; inspect product/cost/refund | Attribution/cost version |
| Churn-rule customer high value | Win-back/care | Identity/consent/churn rule |
| Ticket recurrence | Process/product root-cause ticket | Case-mix and ownership |

## 8. Measuring value

Decision time, action acceptance/closure, SLA, realized vs expected impact, false-positive rate, repeated issue rate và control-group/incrementality khi có. Không gán toàn bộ outcome change cho dashboard nếu không có attribution design.
