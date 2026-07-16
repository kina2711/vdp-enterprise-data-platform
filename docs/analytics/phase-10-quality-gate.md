# G10 — Quality Gate Business Analytics & Decision Support

**Ngày đánh giá:** 16/07/2026  
**Trạng thái:** `APPROVED`  
**Lệnh duyệt:** `CONFIRM PHASE 10`

## 1. Kết luận đề xuất

Phase 10 đã tạo target analytics design từ decision operating model đến semantic metrics, analytical marts, dashboard portfolio/wireframes, diagnostic/action workflow, study backlog, dual-BI delivery và UAT. Các metric chưa có business/source authority vẫn giữ `BLOCKED_BY_OWNER`; không có analytical finding nào được bịa từ dữ liệu thật hoặc mock design.

Đề xuất PASS G10 về chất lượng thiết kế, không phải production certification hoặc runtime implementation.

## 2. Quyết định D10 đề nghị phê duyệt

| ID | Quyết định |
|---|---|
| D10-001 | Analytics product được quản trị theo decision, không theo dashboard/report rời rạc. |
| D10-002 | Mỗi dashboard có Executive→Diagnostic→Operational→Detail và action feedback. |
| D10-003 | KPI hierarchy gồm outcome, driver, guardrail, diagnostic measure và operational signal. |
| D10-004 | Metric truth nằm trong versioned contract/semantic layer, không trong BI workbook. |
| D10-005 | Superset là baseline; Power BI optional và bắt buộc parity. |
| D10-006 | Booking dashboard là P0 analytics product đầu tiên. |
| D10-007 | Finance tách order/payment/cash/revenue/refund/cost và accounting time. |
| D10-008 | Inventory dùng movement/checkpoint/as-of; không daily-table truth. |
| D10-009 | Marketing tách platform conversion khỏi reconciled outcome và profit. |
| D10-010 | Customer metrics phụ thuộc governed identity; phone không là key. |
| D10-011 | Churn/CLV/loyalty/attribution/cost metrics mang rule/model version và owner approval. |
| D10-012 | “Root cause” causal chỉ dùng khi evidence đủ; mặc định ghi contributing drivers/confidence. |
| D10-013 | Anomaly chỉ alert khi fresh, material và actionable. |
| D10-014 | Action có owner/due/evidence/expected outcome/dedup/feedback. |
| D10-015 | Executive dashboard chỉ reference certified domain metrics. |
| D10-016 | Analytical study không phát hành recommendation như fact trước validation. |
| D10-017 | BI detail tuân RLS/CLS/audit; aggregate fallback khi không đủ quyền. |
| D10-018 | Analytics UAT dùng synthetic scenario/seed/provenance, không dữ liệu thật. |

## 3. Gate checklist

| Tiêu chí | Kết quả | Evidence |
|---|---|---|
| Operating model/lifecycle/ownership/value | PASS | `analytics-operating-model.md` |
| Decision/KPI/MECE framework | PASS | `decision-and-kpi-framework.md` |
| Semantic architecture/dual-BI | PASS | `semantic-layer-architecture.md` |
| Metric catalog có grain/time/owner/status/action | PASS | `metric-catalog.csv` |
| Driver trees và diagnostic flow | PASS | `driver-trees.md` |
| Analytical marts có grain/key/time/DQ/access/freshness | PASS | `analytical-mart-register.csv` |
| Metric lineage/traceability coverage | PASS | `metric-lineage-and-traceability.csv` |
| Validation/reconciliation/parity | PASS | `metric-validation-and-reconciliation.md` |
| Dashboard portfolio và 7 domain specs/wireframes | PASS | dashboard artifacts |
| Anomaly/root-cause/action | PASS | framework document |
| Analytical study backlog | PASS | `analytical-study-backlog.csv` |
| Superset/Power BI design | PASS | delivery document |
| Decision-scenario UAT | PASS | 30 scenarios |
| Real-data/greenfield boundary | PASS | All artifacts |

## 4. Những gì G10 không phê duyệt

Booking state/SLA, Finance accounting/cost, Inventory policies, Pancake/API/attribution, Customer identity/churn/CLV, Loyalty tier/economics, CSKH SLA, production RLS/provider và Power BI licensing vẫn cần owner/POC. G10 phê duyệt structure và gates, không phê duyệt giá trị business metric.

## 4.1. Automated QA

QA xác nhận 22 artifacts; 78 metrics và 78 lineage rows khớp 1:1; 20 analytical marts; 11 dashboard products; 18 analytical studies; 30 UAT scenarios. Tất cả CSV có số cột nhất quán, ID không trùng, mart/dashboard/business-rule/source-authority references hợp lệ và local Markdown links không hỏng.

## 5. Definition of Done

- CSV parse được, ID unique, metric catalog và lineage 1:1.
- Mart/dashboard/metric references hợp lệ.
- Mọi metric owner-blocked không bị gọi certified.
- Mỗi dashboard trả lời what/anomaly/driver/impact/action.
- UAT, access, freshness, reconciliation, parity và adoption/outcome rõ.
- Không có real data/sample/screenshot hoặc causal/production overclaim.
- Dừng tại G10 chờ owner confirmation.

## 6. Approval record

| Vai trò | Trạng thái | Bằng chứng |
|---|---|---|
| Analytics Architecture self-review | COMPLETED | 22 artifacts + automated cross-register QA |
| Project Owner | APPROVED | `CONFIRM PHASE 10` ngày 16/07/2026 |

**Kết quả gate:** G10 đã được chủ dự án phê duyệt. Toàn bộ Phase 1–10 hiện là baseline tài liệu đã duyệt; chưa có nghĩa platform runtime đã được triển khai. Bước tiếp theo phải được chủ dự án chọn và cho phép rõ ràng.
