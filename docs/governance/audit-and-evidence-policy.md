# Chính sách Audit và Evidence

## 1. Audit event classes

- Authentication/session/service identity.
- Grant/revoke/role/policy/masking/RLS change.
- Restricted data query/export/download/BI refresh.
- Contract/schema/model/metric/policy change and approval.
- Identity merge/unmerge and stewardship decision.
- DQ/reconciliation/publication/exception lifecycle.
- Retention/delete/legal hold/backup/restore action.
- Admin/break-glass/secret rotation/security incident.

## 2. Audit schema tối thiểu

`audit_event_id`, actor/workload identity, role, action, resource/asset, purpose/ticket, environment, result, reason, event/recorded time, correlation/run/commit/contract version, source system, policy decision, client metadata đã giảm thiểu.

Không log query payload/direct PII/secret. Nếu query text cần audit, redact literal/credential và control access.

## 3. Evidence bundle cho gate/release

| Evidence | Nội dung |
|---|---|
| Design approval | decision IDs, approver role, date, version |
| Contract | machine-readable contract + compatibility result |
| Quality | tests, reconciliation, failed/quarantine summary redacted |
| Lineage | declared/observed graph and confidence/coverage |
| Security | access negative/positive, masking, secret scan |
| Operations | run, freshness, publish marker, incident/exception |
| Change | diff, impact, consumer approvals, rollback/parity |

Evidence gắn commit/image/contract/model/scenario/seed; generated runtime data không commit nếu policy cấm, chỉ redacted summary/checksum/URI.

## 4. Integrity và access

Append-only/immutable storage where feasible, checksum/signature, restricted writer, readonly auditor, synchronized time, retention class, backup/restore. Audit admin actions also audited. Portfolio không được tuyên bố WORM/compliance certification nếu chưa triển khai/kiểm chứng.

## 5. Review

Automated alert cho unauthorized grant, repeated denied access, export, break-glass, missing audit source, clock gap và policy change. Periodic human review theo risk; review output có reviewer, scope, findings, remediation.

## 6. Audit is not observability

Logs/metrics giúp debug; audit chứng minh actor/action/policy. Cùng event có thể feed hai mục đích nhưng schema, access và retention khác. Phase 7 sẽ chốt collection/alert/RPO/RTO; Phase 6 chốt required events/evidence.

