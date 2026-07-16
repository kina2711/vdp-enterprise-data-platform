# Roadmap Enterprise Data Platform VDP

**Trạng thái:** Đã được chủ dự án phê duyệt ngày 16/07/2026  
**Phiên bản đường cơ sở:** 1.0  
**Ngày lập đường cơ sở:** 16/07/2026  
**Phạm vi:** Chỉ áp dụng cho `VDP_data_pipeline` / `VDP_Base`  
**Tiền đề:** Phase 1 đã được chủ dự án phê duyệt ngày 16/07/2026  
**Trạng thái quyết định:** G1.5 đến G10 đã đạt. Toàn bộ baseline tài liệu Phase 1–10 đã được chủ dự án phê duyệt. Chưa có execution wave/runtime nào được khởi động; các semantics `BLOCKED_BY_OWNER` tiếp tục bị chặn khỏi certified metric/dashboard.

## Bộ tài liệu

| File | Mục đích |
|---|---|
| [00-master-roadmap.md](00-master-roadmap.md) | Roadmap tổng thể, critical path, workstream, phase gate, Mermaid flowchart và Gantt |
| [01-detailed-milestones.md](01-detailed-milestones.md) | Backlog triển khai chi tiết theo milestone, gồm thư mục, source code, tài liệu, dependency, DoD và bằng chứng nghiệm thu |
| [02-deliverable-register.md](02-deliverable-register.md) | Danh mục file/deliverable dự kiến, owner, thời điểm tạo và quality gate |
| [03-bi-delivery-strategy.md](03-bi-delivery-strategy.md) | Chiến lược BI đa lựa chọn: Superset mặc định, Power BI tùy chọn và nguyên tắc metric parity |
| [04-phase-summary.md](04-phase-summary.md) | Bảng tóm tắt Phase 1–10 theo đúng cách đánh số của chủ dự án, dependency và cổng chuyển phase |
| [05-project-positioning.md](05-project-positioning.md) | Nguyên tắc định vị bắt buộc: hệ thống greenfield độc lập, không phải thay thế hay xây lại hệ thống cũ |
| [phase-1.5-quality-gate.md](phase-1.5-quality-gate.md) | Cổng phê duyệt roadmap và các assumption cần chủ dự án quyết định |
| [../implementation-plan/README.md](../implementation-plan/README.md) | Phase 9: execution baseline chi tiết, register file/code/docs/test, dependency, capacity, risk và G9 |
| [../analytics/README.md](../analytics/README.md) | Phase 10: decision products, semantic metrics, marts, dashboard wireframes, studies, UAT và G10 |

## Cách sử dụng

1. Phê duyệt hoặc điều chỉnh assumptions, NFR và thứ tự domain trong master roadmap.
2. Chỉ chuyển milestone sang `Ready` khi prerequisites và upstream gate đã đạt.
3. Mỗi milestone phải lưu acceptance evidence; hoàn thành tài liệu không đồng nghĩa production-ready.
4. Mọi thay đổi kiến trúc phải cập nhật ADR, dependency, Gantt và deliverable register.
5. Không sử dụng dữ liệu thật trong `VDP_Base/dataset/**` cho demo, test, benchmark hoặc populate hệ thống mới.

## Trạng thái quy ước

`Đề xuất` → `Đã phê duyệt` → `Sẵn sàng` → `Đang thực hiện` → `Đang kiểm chứng` → `Hoàn tất`  
Ngoại lệ: `Bị chặn`, `Hoãn`, `Đã loại bỏ`.

## Nguồn bằng chứng

Roadmap được thiết kế từ fingerprint project đã xác minh `MATCH`, technical memory của skill VDP, 38 DAG, 83 DDL, structural profile của 887 OLTP extract và 83 staging extract, 7 Tableau Prep package/1.193 nodes, 166 relationship hypotheses và tám phần Prompt. Dataset thật chỉ được dùng ở mức cấu trúc; không có row value nào được đưa vào roadmap.
