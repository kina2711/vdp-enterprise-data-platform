# G9 — Quality Gate Kế hoạch triển khai chi tiết

**Ngày đánh giá:** 16/07/2026  
**Trạng thái:** `APPROVED`  
**Lệnh duyệt:** `CONFIRM PHASE 9`

## 1. Kết luận đề xuất

Phase 9 đã chuyển kiến trúc, modeling, governance, DataOps và BA baseline thành execution plan theo release outcome. Plan có work package, file/code/docs/test/evidence, dependency, critical path, capacity range, risk, blocker, environment/promotion/rollback và requirement coverage.

Đề xuất PASS G9 về chất lượng kế hoạch. PASS không có nghĩa code/runtime đã được triển khai hoặc các owner-blocked semantics đã được duyệt.

## 2. Quyết định D9 đề nghị phê duyệt

| ID | Quyết định |
|---|---|
| D9-001 | Booking/Operations là release end-to-end đầu tiên và critical path MVP. |
| D9-002 | WIP cho một người: 1 build package + 1 discovery blocker + 1 maintenance khẩn cấp. |
| D9-003 | Contract-first, synthetic-first, walking-skeleton, reconciliation-first. |
| D9-004 | Không tạo scaffold toàn bộ; file được tạo just-in-time khi package đạt DoR. |
| D9-005 | Target 50 tuần được giữ; forecast risk-adjusted 56–68 tuần dùng để quản trị, không phải deadline mới. |
| D9-006 | 20% capacity tối thiểu dành cho test/docs/security/evidence. |
| D9-007 | R0–R3 là MVP; enterprise branches không chặn Booking release. |
| D9-008 | Source/business MUST blocker ngăn code semantic/certified publish tương ứng. |
| D9-009 | Core và optional component tuân activation trigger; không chạy full stack mặc định. |
| D9-010 | Kafka/Debezium/Iceberg baseline phải qua interoperability/replay POC trước platform hóa. |
| D9-011 | Superset baseline; Power BI optional nhưng phải dùng cùng semantic truth và parity test. |
| D9-012 | Artifact build once/promote same digest; rollback dùng LKG và rebuild từ raw khi cần. |
| D9-013 | `prod-like` là lab synthetic, không là production HA claim. |
| D9-014 | Critical DQ/security/provenance/reconciliation/restore failures là stop-the-line. |
| D9-015 | Executive/AI-ready chỉ dùng certified domain marts; không future leakage hoặc formula fork. |
| D9-016 | Final README/case study định vị hệ thống greenfield độc lập tự xây, synthetic-only. |
| D9-017 | Sau G9, Phase 10 là Business Analytics & Decision Support theo numbering dự án. |

## 3. Gate checklist

| Tiêu chí | Kết quả | Evidence |
|---|---|---|
| Execution/release strategy | PASS | `00`, `01` |
| Mỗi work package có objective/deliverable/dependency/owner/effort/gate/outcome | PASS | `02` |
| Milestone có directories/code/docs/tests/risk/DoD | PASS | `03`–`06` |
| Critical path/parallel/forbidden concurrency | PASS | `07` |
| Capacity/complexity/range/reserve/reforecast | PASS | `08` |
| Environment/promotion/rollback/release | PASS | `09` |
| Risk có trigger/mitigation/contingency/owner | PASS | `10` |
| 42 requirements mapped sang execution | PASS | `11` |
| Owner blockers có resolution/unlock/contingency | PASS | `12` |
| File creation sequence tránh scaffold rỗng | PASS | `13` |
| Mermaid Gantt và calendar gates | PASS | `14` |
| Synthetic-only/greenfield boundary | PASS | Toàn bộ bộ tài liệu |

## 4. Open decisions không được hợp thức hóa bởi G9

25 blocker trong `12-blocker-resolution-plan.csv`, production provider/budget, exact RPO/RTO, Power BI license/gateway, API access và optional component triggers. G9 chỉ phê duyệt cách xử lý chúng.

## 4.1. Automated QA

QA xác nhận 17 artifacts; 40 work packages; 82 planned code/config assets; 40 planned documents; 48 test/evidence controls; 30 risks; 42/42 requirements được mapping; 25 blocker-resolution items. Tất cả CSV có số cột nhất quán, primary ID không trùng, planned path không trùng, WP/TST/BLK reference hợp lệ và local Markdown links không hỏng.

## 5. Definition of Done Phase 9

- Machine-readable registers parse được, ID unique và cross-reference hợp lệ.
- 42/42 requirement Phase 8 có primary work package và evidence plan.
- Work package không hứa publish khi semantic còn owner-blocked.
- Timeline nêu assumption/range/rebaseline, không false precision.
- Kế hoạch bao phủ BA, DE, AE, DataOps, Governance, BI/Analytics, AI-ready và documentation.
- Dừng trước execution/Phase 10 cho tới owner confirmation.

## 6. Approval record

| Vai trò | Trạng thái | Bằng chứng |
|---|---|---|
| Architecture/Program self-review | COMPLETED | Artifacts + automated QA |
| Project Owner | APPROVED | `CONFIRM PHASE 9` ngày 16/07/2026 |

**Kết quả chuyển gate:** G9 đã được chủ dự án phê duyệt; được phép bắt đầu Phase 10 — Business Analytics & Decision Support. Việc phê duyệt G9 không tự động khởi động các execution wave hoặc cấp quyền publish metric còn owner-blocked.
