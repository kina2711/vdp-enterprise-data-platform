# Analytics Acceptance và UAT

## 1. Entry criteria

Decision canvas, metric/mart contracts, owner sign-off, source authority, synthetic expected scenarios, DQ/reconciliation, semantic mapping, access matrix, freshness SLO và dashboard wireframe đã sẵn sàng. Metric owner-blocked không được dùng như certified expected result.

## 2. Acceptance dimensions

- Meaning: user diễn giải metric đúng, biết time/filter/limitation.
- Correctness: golden scenario, reconciliation và dual-BI parity.
- Diagnostic: variance drill tới driver/entity không double count.
- Action: user tạo/assign/close action có evidence.
- Trust: freshness/DQ/certification visible.
- Security: unauthorized drill bị chặn/audit.
- Usability/performance: persona hoàn thành quyết định trong time budget.
- Value: action/adoption/outcome có feedback plan.

## 3. Scenario suite

| UAT | Product | Scenario | Acceptance |
|---|---|---|---|
| AN-UAT-001 | Booking | Conversion giảm do show-up | Funnel contribution đúng; drill source/slot/branch; action |
| AN-UAT-002 | Booking | Wait P90 tăng do capacity/service mix | Không kết luận volume đơn thuần; affected slots rõ |
| AN-UAT-003 | Booking | Late/no-show boundary | Theo approved rule version; metric draft nếu thiếu |
| AN-UAT-004 | Booking | Stale events | Banner/alert; suppress unsafe action |
| AN-UAT-005 | Booking | Unauthorized employee/customer drill | Denied, audit, aggregate fallback |
| AN-UAT-006 | Finance | Cash tăng nhưng revenue không tăng cùng kỳ | Bridge timing/receivable rõ |
| AN-UAT-007 | Finance | Partial payment và refund | Ledger/net values đúng; orphan visible |
| AN-UAT-008 | Finance | Margin giảm do mix/COGS | Contribution reconcile và residual visible |
| AN-UAT-009 | Finance | AR concentration | Pareto debtor/action queue đúng |
| AN-UAT-010 | Inventory | OOS do one-sided transfer | Data/process issue trước reorder recommendation |
| AN-UAT-011 | Inventory | Overstock/slow Pareto | Priority by value/materiality; action/guardrail |
| AN-UAT-012 | Inventory | Missing lead time | No reorder quantity; input gap visible |
| AN-UAT-013 | Marketing | Platform conversions > paid outcomes | Hai số tách, linkage/unmapped rõ |
| AN-UAT-014 | Marketing | ROAS cao net margin thấp | Driver cost/mix/refund/attribution được giải thích |
| AN-UAT-015 | Marketing | Campaign unmapped | Không phân bổ tùy ý; completeness alert |
| AN-UAT-016 | Marketing | Attribution model changes | Versions không trộn; comparator/restate rõ |
| AN-UAT-017 | Customer | Shared phone identity conflict | Không merge; counts/segments safe |
| AN-UAT-018 | Customer | Cohort retention mix shift | Slice/mix caveat; no Simpson conclusion |
| AN-UAT-019 | Customer | Late return changes historical value | Restatement/version visible |
| AN-UAT-020 | Loyalty | Earn/burn/expire/tier boundary | Ledger/as-of/effective-date đúng |
| AN-UAT-021 | Loyalty | Program redeemers appear better | Confounding caveat; no causal ROI claim |
| AN-UAT-022 | CSKH | SLA pause/reopen | Clock follows owner policy |
| AN-UAT-023 | CSKH | Agent volume high but case complexity high | No unfair ranking; case-mix guardrail |
| AN-UAT-024 | Executive | One domain metric not certified | “Not certified”; no fallback estimate |
| AN-UAT-025 | Executive | Cross-domain variance | Drill references domain metric, no formula fork |
| AN-UAT-026 | Action | Duplicate alert/recommendation | Dedup key prevents duplicate handoff |
| AN-UAT-027 | Action | Action completed without outcome | Remains awaiting measurement, not success |
| AN-UAT-028 | BI parity | Superset vs Power BI same context | Within approved tolerance |
| AN-UAT-029 | Performance | Concurrent users/cached dashboard | Meets benchmark or fails certification transparently |
| AN-UAT-030 | Data boundary | Screenshot/demo/evidence | Synthetic seed/provenance; no real row/value |

## 4. Exit criteria

100% MUST scenarios pass; zero Sev-1/2; all certified metrics owner-approved and reconciled; parity/access/freshness pass; persona completes decision journey; open limitations visible; action feedback instrumented. Dashboard aesthetics cannot waive correctness/security.

## 5. Evidence

UAT run ID, build/metric/mart/dashboard versions, synthetic seed, persona/entitlement, filter/time context, expected/actual, screenshots sanitized, query/test evidence, defect/action/sign-off.
