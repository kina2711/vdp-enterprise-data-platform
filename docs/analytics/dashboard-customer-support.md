# Dashboard Customer Support

## Decision product

- Persona: CSKH Manager, Team Lead, Agent.
- Moment: đầu ca, khi backlog/SLA risk, weekly reason/process review.
- Objective: giảm thời gian phản hồi/xử lý và reopen trong khi ưu tiên đúng severity/customer impact.
- Mart: `MART-017`; action handoff `MART-018`.
- Blocker: ticket state, SLA start/stop/pause/calendar/timezone/reopen policy.

## Pages

1. Command Center: inflow, backlog, SLA risk, capacity, freshness.
2. Queue: priority × age × impact × due time; assign/escalate.
3. SLA Diagnostics: response/resolution distribution, stage wait, dependency.
4. Reason Pareto: channel/reason/product/branch and recurrence.
5. Team View: workload/complexity-adjusted outcomes; không rank agent chỉ theo volume.
6. Ticket Detail: governed timeline, pause/reopen, customer/order context theo quyền.

```text
┌ SLA policy/calendar | Team/Channel | Freshness/DQ ┐
├ New tickets ┬ Backlog* ┬ At-risk* ┬ Response P90* ┬ Reopen* ┤
├ Queue age/severity heatmap ─────┬ SLA stage-time decomposition ┤
├ Reason Pareto & trend ──────────┬ Capacity/skill dependency ───┤
├ Ticket action queue: assign/escalate/fix process/contact ───────┤
└ Closure quality and repeat-issue feedback ──────────────────────┘
```

## Root-cause discipline

Tách demand volume/mix, capacity/skill, queue policy, waiting customer/other team/system và resolution quality. Agent-level comparison cần complexity/case-mix guardrail; không dùng metric để trừng phạt khi process/system là driver.

## Success

Giảm at-risk/backlog aging, response/resolution P90 và reopen; tăng first-contact resolution nếu definition approved; action vào root process với recurrence giảm. RLS team/ticket/customer, audit detail access.
