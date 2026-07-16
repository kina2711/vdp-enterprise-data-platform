# Dashboard Booking & Operations

## Decision product

- Persona: Operations Manager, Branch Manager, scheduler/reception.
- Moment: đầu ca, mỗi 15–60 phút, khi backlog/SLA vượt materiality.
- Objective: tăng hành trình booking→service→paid mà không làm giảm SLA/chất lượng.
- Sources/marts: authoritative booking/check-in/service/order/payment events → `MART-001..003`, payment linkage từ `MART-004`.
- Status: `BLOCKED_BY_OWNER` cho state/no-show/cancel/walk-in/allocation; chỉ mock/wireframe trước approval.

## Questions

1. Demand, backlog và capacity hiện tại ra sao?
2. Stage nào giảm conversion so target/baseline?
3. Branch/service/time-slot/employee nào đóng góp material?
4. Booking cụ thể nào sắp breach hoặc cần action?
5. Action trước đã giảm wait/no-show/drop-off chưa?

## Page architecture

| Page | Mục đích | Visual chính | Action |
|---|---|---|---|
| Command Center | Outcome, freshness, alert, target variance | KPI with context; funnel; hourly demand/capacity | Chọn exception class |
| Funnel Diagnostics | Stage conversion và contribution | Funnel + variance bridge + cohort | Điều tra stage/branch/source |
| Capacity & SLA | Wait/service duration/backlog | Heatmap slot×branch; P50/P90; queue age | Reassign performer/slot |
| Exception Queue | Prioritized bookings | Table with severity/age/owner/reason/next action | Assign/reschedule/contact/escalate |
| Detail | Governed journey | Event timeline | Resolve/correct/raise DQ issue |

## Wireframe

```text
┌ Freshness / Data Quality / Selected date-role / Branch scope ┐
├ Booking volume ┬ Show-up* ┬ Wait P90 ┬ Backlog ┬ Paid conversion* ┤
├ Funnel with target & variance bridge ─────┬ Capacity heatmap ────┤
├ Top contributing branch/service/source ───┬ SLA risk trend ──────┤
├ Prioritized exception queue: entity | reason | owner | due | action ┤
└ Action outcome: opened / closed in SLA / estimated vs actual impact ┘
* owner-blocked until approved
```

## Diagnostic path

Freshness/DQ → outcome variance → stage contribution → volume/rate/mix/time → branch/service/source → employee only with allocation rule → booking timeline → action. “Root cause” label chỉ dùng nếu process evidence xác nhận; dashboard mặc định dùng contributing drivers.

## Access và UAT

Branch RLS; employee/customer detail restricted; phone masked. UAT covers normal, reschedule, no-show boundary, late cancel, walk-in, multi-performer, stale data, unauthorized drill và action closure. Success: giảm time-to-identify bottleneck, exception aging và SLA breach; không đo chỉ bằng dashboard views.
