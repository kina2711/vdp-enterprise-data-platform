# Use Cases — Booking/Operations MVP

## UC-BO-001 — Capture booking lifecycle

**Actors:** Booking source, DE pipeline. **Precondition:** source/event contract active. **Trigger:** create/update/reschedule/cancel.  
**Main flow:** validate schema/key/version → land immutable raw → standardize operation/time → create canonical event → update accumulating projection → DQ/reconcile → publish.  
**Alternates:** duplicate ignored logically but audited; out-of-order reorders/restates; delete becomes explicit event.  
**Exceptions:** missing key/schema break quarantined; source gap creates incident.  
**Postcondition:** event traceable by source locator; projection consistent.  
**Acceptance:** SRS-FR-001–007 scenarios pass.

## UC-BO-002 — Manage old cancellation/reschedule

**Actor:** Operations source/user. **Trigger:** booking created in older period changes today.  
Pipeline captures change through CDC/updated watermark, appends event, restates impacted state/period, invalidates affected cache and republishes only after reconciliation. Không xóa history.  
**Acceptance:** old booking appears in cancellation/reschedule numerator/denominator according approved event-time/appointment-time metric contract.

## UC-BO-003 — Resolve customer identity

**Actors:** Identity engine, Customer Steward.  
Source identity maps via governed evidence; deterministic strong match can resolve; phone-only/ambiguous creates review. Steward merge/unmerge is audited and downstream partitions restated.  
**Acceptance:** shared/changed phone synthetic cases do not false merge; unresolved remains countable.

## UC-BO-004 — Record arrival/check-in

Check-in attempt is independent event. FaceID-like synthetic evidence remains restricted; mart only sees approved minimized match status/confidence. Multiple/unmatched attempts retained. Check-in does not imply service completed.  
**Acceptance:** count and arrival KPI use explicit eligible event rule; no biometric/direct identifier in BI.

## UC-BO-005 — Link service execution

Service event links explicit booking where available; unmatched/multiple candidates use bridge status/confidence. Service branch/provider roles separate from booking/selling/caring roles.  
**Acceptance:** no row multiplication; allocations sum by approved rule; ambiguous linkage visible.

## UC-BO-006 — Monitor operations dashboard

**Actor:** Operations Manager. **Trigger:** scheduled/intraday review.  
Open overview → see KPI/target/trend/data-as-of → anomaly → driver tree → branch/service/slot/employee role → prioritized exceptions → detail token → assign action.  
**Acceptance:** user answers what/abnormal/why/who/action without local metric formulas.

## UC-BO-007 — Handle critical DQ/freshness failure

Critical test fails → publish blocked → LKG/stale indicator → alert owner/runbook → quarantine/root cause → bounded replay → reconcile → owner validates → republish. Privacy breach does not serve LKG if unsafe.  
**Acceptance:** BI never displays failed new publication as healthy.

## UC-BO-008 — Replay/backfill Booking interval

Authorized user specifies bounded interval/keys/as-of/reason. System captures before controls, runs idempotently, recomputes impacted state/mart, reconciles, logs delta, publishes atomically.  
**Acceptance:** second replay produces no logical duplicate and same approved result.

## UC-BO-009 — Compare Superset and Power BI

When optional profile enabled, execute same semantic fixture/filter/RLS persona. Compare numerator/denominator/date/currency/refund/access. Divergence blocks Power BI release.  
**Acceptance:** 100% critical metric parity.

## UC-BO-010 — Prioritize no-show/SLA actions

System lists exceptions with reason/priority/owner/SLA/next action based on approved rule. User accepts/reassigns/closes with outcome. MVP records analytical action state only; no automatic operational write-back/contact.  
**Blocker:** priority, no-show window, SLA and permissible action require Operations approval.

