# G8 — Quality Gate Business Analysis

**Ngày đánh giá:** 16/07/2026  
**Trạng thái:** `APPROVED`  
**Phạm vi:** Baseline BA toàn enterprise; Booking/Operations là vertical slice chi tiết  
**Lệnh duyệt yêu cầu:** `CONFIRM PHASE 8`

## 1. Kết luận đề xuất

Phase 8 đã tạo baseline có cấu trúc, truy vết và machine-readable cho requirement, process, exception, rule, source authority, logical field, mapping và UAT. Các logic chưa có owner được đánh dấu `BLOCKED_BY_OWNER`; đây là điều kiện trước implementation/certification của từng domain.

Đề xuất **PASS G8 về chất lượng thiết kế BA**. PASS G8 phê duyệt phương pháp, phạm vi, backlog và guardrail; không tự động phê duyệt các rule còn owner-blocked.

## 2. Quyết định D8 đề nghị phê duyệt

| ID | Quyết định |
|---|---|
| D8-001 | Dùng evidence status `CONFIRMED/OBSERVED/INFERRED/PROPOSED/BLOCKED_BY_OWNER/UNKNOWN`. |
| D8-002 | Booking/Operations là vertical slice đầu tiên; enterprise domains giữ trong backlog và RTM. |
| D8-003 | Trace bắt buộc: objective→process→requirement→rule→source→model→test→KPI/action. |
| D8-004 | Tableau Prep, DAG/view và DDL tham chiếu chỉ là discovery evidence, không phải business authority. |
| D8-005 | Không code/publish MUST semantic có rule/source còn `BLOCKED_BY_OWNER`. |
| D8-006 | Booking event history và current/accumulating snapshot tách biệt; không tái tạo daily legacy. |
| D8-007 | created/appointment/check-in/service/order/payment là các mốc riêng. |
| D8-008 | Booking, service session, order, payment, refund là grain độc lập. |
| D8-009 | Serving/selling/caring branch và performing/sales/caring employee là vai trò khác nhau. |
| D8-010 | Phone/email chỉ là identity evidence; merge cần steward, audit và reversible. |
| D8-011 | Cash-in, refund, revenue, COGS, net margin chỉ certified sau Finance sign-off. |
| D8-012 | Attribution model/window phải version hóa; unmapped campaign không phân bổ tùy ý. |
| D8-013 | Loyalty dùng transaction ledger + effective dating; tier/expiry/redemption cần owner. |
| D8-014 | Inventory dùng movement ledger + checkpoint/as-of; daily table không là nguồn mặc định. |
| D8-015 | Dashboard acceptance dựa trên quyết định và action, không chỉ hiển thị KPI. |
| D8-016 | Superset và Power BI đọc cùng certified semantic definitions và qua parity UAT. |
| D8-017 | UAT dùng synthetic scenario có seed/provenance; real dataset không vào build/test/demo. |
| D8-018 | Sau G8 chuyển Phase 9 — kế hoạch triển khai chi tiết; chưa tự động code. |

## 3. Checklist

| Gate item | Kết quả | Evidence |
|---|---|---|
| BA methodology/evidence policy | PASS | `ba-methodology-and-evidence-status.md` |
| Stakeholder/approval map | PASS | `stakeholder-register.csv` |
| Capability/value stream | PASS | `business-capability-map.md` |
| BRD enterprise | PASS | `brd-vdp-enterprise-data-platform.md` |
| SRS Booking MVP | PASS | `srs-booking-operations-mvp.md` |
| BPMN-like main/exception flows | PASS | 2 BPMN documents |
| Use case và sequence | PASS | 2 use-case files + sequence diagrams |
| CRUD/exception catalog | PASS | CSV catalogs |
| Business ERD alignment | PASS | `business-erd-crosswalk.md` + Phase 5 |
| Glossary/rules | PASS | Machine-readable registers |
| Source authority/STM | PASS_WITH_BLOCKERS | Confidence/blocker explicit |
| Data dictionary | PASS | Critical logical fields; không real examples |
| Requirement/traceability | PASS | Catalog và RTM 1:1 |
| Acceptance/UAT | PASS | Synthetic decision/edge scenarios |
| Discovery backlog | PASS | Wave/dependency/owner/exit rõ |
| Real-data boundary | PASS | Không đọc/copy/import row data |
| Greenfield framing | PASS | Không migration/rebuild/replacement framing |

Automated QA xác nhận: 21 stakeholder, 25 process CRUD, 28 exception, 60 glossary term, 49 business rule, 25 source-authority concept, 56 logical field, 31 mapping, 42 requirement với 42 RTM row, 30 assumption/decision/question và 22 UAT scenario.

## 4. Owner blockers có chủ đích

Booking state/SLA/walk-in; identity survivorship; branch/employee allocation; order/void/discount/tax; cash-in/refund/revenue/AR/COGS/cost; inventory movement/UOM/negative stock; Pancake/API/attribution; loyalty tier/expiry; churn/CLV; support SLA; privacy retention; RPO/RTO.

Chúng không ngăn phê duyệt baseline BA, nhưng ngăn Domain Definition of Ready và certified publish tương ứng.

## 5. Definition of Done

- Tài liệu tiếng Việt; thuật ngữ kỹ thuật giữ khi cần chính xác.
- Mỗi khái niệm tranh chấp có status/owner và không trình bày như fact.
- Requirement MUST có owner, acceptance và RTM.
- Mô hình dùng grain/event/as-of phù hợp, không sao chép daily legacy.
- Analytics nối tới root cause, affected entity và action.
- Real-data boundary và greenfield framing được duy trì.
- CSV parse được, ID không trùng, requirement catalog khớp RTM.
- Chờ chủ dự án xác nhận G8 trước Phase 9.

## 6. Approval record

| Vai trò | Trạng thái | Bằng chứng |
|---|---|---|
| Architecture/BA self-review | COMPLETED | Artifacts + automated QA |
| Project Owner | APPROVED | `CONFIRM PHASE 8` ngày 16/07/2026 |

**Kết quả chuyển gate:** G8 đã được chủ dự án phê duyệt; được phép bắt đầu Phase 9 — Kế hoạch triển khai chi tiết. Các rule/source còn `BLOCKED_BY_OWNER` vẫn không được code hoặc certified publish cho tới khi owner tương ứng phê duyệt.
