# Phase 8 — Business Analysis

> ERD nghiệp vụ rút gọn và đối chiếu Phase 5: [business-erd-crosswalk.md](business-erd-crosswalk.md).

**Mã bộ tài liệu:** VDP-P08-BA  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt tại G8 ngày 16/07/2026  
**Phạm vi:** VDP greenfield, synthetic-only; Booking/Operations là vertical slice đầu tiên  
**Owner:** BA Lead role; Business Owners accountable cho rule/acceptance theo domain

## 1. Kết quả Phase 8

Phase 8 formalize nhu cầu và bằng chứng theo chuỗi:

`business problem → stakeholder/decision → process/exception → requirement → rule → source authority → model/contract → test/DQ → KPI/dashboard/action`

Booking/Operations được mô tả chi tiết end-to-end để làm MVP. Customer/Loyalty, Finance, Inventory, Marketing, CSKH, Workforce, BI và AI-ready được đưa vào enterprise requirement/source/rule/discovery backlog có dependency rõ.

## 2. Nguyên tắc bằng chứng

- `CONFIRMED`: chủ dự án/guardrail/gate đã phê duyệt.
- `OBSERVED`: có trong source/DDL/Tableau metadata hoặc structural catalog.
- `INFERRED`: suy luận có căn cứ nhưng chưa có owner validation.
- `PROPOSED`: target design/requirement đề xuất.
- `BLOCKED_BY_OWNER`: không được code/publish trước quyết định nghiệp vụ.
- `UNKNOWN`: thiếu authority/evidence.

Không biến Tableau formula, tên view hay tài liệu tham chiếu thành business truth. Không đọc hoặc đưa dòng dữ liệu thật vào artifacts.

## 3. Bộ tài liệu

| File | Vai trò |
|---|---|
| [ba-methodology-and-evidence-status.md](ba-methodology-and-evidence-status.md) | Cách discovery, evidence, approval và change control |
| [stakeholder-register.csv](stakeholder-register.csv) | Persona, quyết định, nhu cầu, quyền phê duyệt |
| [business-capability-map.md](business-capability-map.md) | Capability và value stream của nền tảng |
| [brd-vdp-enterprise-data-platform.md](brd-vdp-enterprise-data-platform.md) | BRD toàn chương trình |
| [srs-booking-operations-mvp.md](srs-booking-operations-mvp.md) | SRS vertical slice Booking/Operations |
| [bpmn-customer-service-journey.md](bpmn-customer-service-journey.md) | BPMN-like end-to-end lead→loyalty và exception |
| [bpmn-booking-operations.md](bpmn-booking-operations.md) | BPMN-like Booking state/SLA flow |
| [use-cases-booking-operations.md](use-cases-booking-operations.md) | Use cases chính/alternate/exception/acceptance |
| [use-cases-data-platform.md](use-cases-data-platform.md) | Use cases producer, steward, analyst, DataOps, BI |
| [sequence-diagrams.md](sequence-diagrams.md) | CDC/publish, late cancel, identity, dashboard/action sequences |
| [crud-matrix.csv](crud-matrix.csv) | Process × canonical entity C/R/U/D/A |
| [process-exception-catalog.csv](process-exception-catalog.csv) | Exception nghiệp vụ/vận hành và disposition |
| [business-glossary.csv](business-glossary.csv) | Thuật ngữ, definition/status/owner/synonym |
| [business-rules.csv](business-rules.csv) | Rule, trigger, logic, exception, owner, evidence, test |
| [source-authority-matrix.csv](source-authority-matrix.csv) | Authority theo concept/entity/field/time/change |
| [data-dictionary.csv](data-dictionary.csv) | Critical logical fields; không có real examples |
| [source-to-target-mapping.csv](source-to-target-mapping.csv) | Concept/field mapping có confidence/blocker |
| [requirements-catalog.csv](requirements-catalog.csv) | Functional/NFR/governance/analytics requirements |
| [requirements-traceability.csv](requirements-traceability.csv) | Requirement→rule/source/model/test/KPI/owner |
| [assumption-decision-question-log.csv](assumption-decision-question-log.csv) | Assumption, decision, open question và closure evidence |
| [acceptance-and-uat-plan.md](acceptance-and-uat-plan.md) | Personas, scenarios, acceptance, sign-off |
| [domain-discovery-backlog.md](domain-discovery-backlog.md) | Câu hỏi/owner/dependency cho các domain tiếp theo |
| [phase-8-quality-gate.md](phase-8-quality-gate.md) | G8 và D8 cần phê duyệt |

## 4. Ranh giới

- Đây là hệ thống mới độc lập do chủ dự án thiết kế; reference estate chỉ giúp học domain và tạo hypotheses.
- Không mô tả việc migration/cutover/replacement hoặc vận hành thực tế tại doanh nghiệp tham chiếu.
- BA approval không đồng nghĩa source view/key/formula đã được owner doanh nghiệp xác nhận nếu status còn mở.
- Phase 8 không code pipeline/dashboard và không tạo dữ liệu.

## 5. Điểm dừng

G8 đã được phê duyệt. Phase 9 — Kế hoạch triển khai chi tiết đã được phép bắt đầu; các semantics `BLOCKED_BY_OWNER` vẫn giữ nguyên rào chắn.
