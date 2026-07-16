# Kế hoạch Acceptance và UAT

## 1. Mục tiêu

UAT xác nhận hệ thống hỗ trợ quyết định nghiệp vụ đúng nghĩa, không chỉ xác nhận query chạy. Toàn bộ dữ liệu UAT phải do generator tạo, có seed, scenario label và provenance; tuyệt đối không dùng dòng dữ liệu thật.

## 2. Vai trò ký duyệt

| Phạm vi | Accountable sign-off | Người thực hiện chính |
|---|---|---|
| Booking/Operations MVP | Operations Owner | Reception, scheduler, branch manager, analyst |
| Identity/privacy | Data Owner + Privacy/Security | Data Steward, access tester |
| Sales/Finance | Sales Owner + Finance Owner | Sales Ops, accountant, analyst |
| Inventory | Inventory Owner | Warehouse manager, analyst |
| Marketing/Customer/Loyalty | Respective Business Owner | Marketing/CRM/Loyalty analyst |
| Platform/DataOps | Platform Owner | Data Engineer, DataOps, Security |
| BI/Semantic | BI Product Owner + Metric Owner | BI developer, power user |

## 3. Entry criteria

- Requirement, rule, source authority và metric contract trong scope không còn `BLOCKED_BY_OWNER`.
- Synthetic scenario pack được version hóa và tái sinh bằng seed.
- Source contract, model grain, DQ checks, access matrix, lineage và runbook đã sẵn sàng.
- Unit/integration/contract/reconciliation/security tests đã pass trước UAT.
- Expected results do BA và owner lập độc lập với code thực thi.

## 4. Bộ scenario bắt buộc

| UAT ID | Persona | Scenario | Kết quả chấp nhận |
|---|---|---|---|
| UAT-001 | Reception | Tạo→xác nhận→check-in→service complete | Mốc thời gian tách đúng; trạng thái và drill đúng |
| UAT-002 | Scheduler | Đổi lịch nhiều lần | Giữ lịch sử; current appointment đúng; không nhân booking |
| UAT-003 | Operations Owner | Cancel trước/tại/sau threshold | Phân loại đúng boundary theo version rule |
| UAT-004 | Operations Owner | Không check-in quá ngưỡng | No-show chỉ gắn khi đủ điều kiện |
| UAT-005 | Reception | Walk-in | Theo policy được duyệt; không tạo orphan |
| UAT-006 | Branch Manager | Nhiều performer trên session | Allocation đúng và không nhân amount/duration |
| UAT-007 | Data Steward | Hai customer cùng phone | Không auto-merge; issue vào queue |
| UAT-008 | Data Steward | Merge rồi unmerge | Lineage/audit đầy đủ; kết quả reversible |
| UAT-009 | Cashier | Partial payment rồi thanh toán đủ | Order/payment tách; cash-in đúng thời điểm |
| UAT-010 | Finance | Refund liên kết và không liên kết | Chỉ valid refund vào metric; orphan quarantine |
| UAT-011 | Finance | Order, payment, accounting khác kỳ | Revenue/cash/as-of không bị trộn |
| UAT-012 | Warehouse | Transfer đủ và thiếu một vế | Balance đúng; transfer mở tạo alert |
| UAT-013 | Warehouse | Late movement sau checkpoint | Partition/as-of được restate có audit |
| UAT-014 | Loyalty | Earn/burn/expire/duplicate retry | Ledger idempotent; balance đúng as-of |
| UAT-015 | Marketing | Unmapped campaign và nhiều touchpoint | Unmapped riêng; attribution version rõ |
| UAT-016 | CSKH | Ticket pause/reopen | SLA theo calendar/pause/reopen policy |
| UAT-017 | BI User | KPI bất thường→driver→entity→action | Trả lời đủ what/cause/impact/action |
| UAT-018 | Unauthorized User | Drill PII/customer detail | Bị chặn; audit; aggregate vẫn an toàn |
| UAT-019 | DataOps | Event duplicate/out-of-order/replay | Kết quả canonical tương đương và có cảnh báo |
| UAT-020 | DataOps | Dashboard stale/source outage | Freshness banner/alert/runbook đúng |
| UAT-021 | Platform Owner | Restore từ backup | Đạt RPO/RTO được duyệt và reconciliation pass |
| UAT-022 | Analyst | Superset và Power BI cùng filter | Metric certified khớp trong tolerance |

## 5. Quy tắc evidence

Mỗi execution lưu `uat_run_id`, build/contract/rule version, synthetic seed, actor, timestamp, expected/actual result, evidence link và defect ID. Không chấp nhận ảnh dashboard đơn lẻ nếu thiếu query/model/rule version.

## 6. Severity và exit criteria

- Sev-1: sai tiền, sai quyền, mất/nhân dữ liệu, không replay/restore — không được sign-off.
- Sev-2: sai rule/KPI/lineage hoặc workflow cốt lõi — phải sửa hoặc owner ký risk acceptance có thời hạn.
- Sev-3: usability/documentation không làm sai quyết định — có thể vào backlog có owner/date.
- 100% MUST scenarios pass; 0 Sev-1/Sev-2 mở; reconciliation trong tolerance owner duyệt; access/privacy tests pass; sign-off được ghi trong decision log.

## 7. Regression

Mọi thay đổi source contract, state machine, business rule, metric formula, attribution/cost allocation hoặc semantic model phải kích hoạt tập UAT liên quan qua RTM. Baseline chỉ được cập nhật khi Metric/Data Owner phê duyệt.
