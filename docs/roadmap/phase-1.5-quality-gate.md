# Cổng chất lượng Phase 1.5 — Roadmap tổng quan

**Mã cổng:** G1.5  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** `ĐẠT — ĐÃ ĐƯỢC CHỦ DỰ ÁN PHÊ DUYỆT`  
**Ngày phê duyệt:** 16/07/2026  
**Quyết định:** Chủ dự án xác nhận `Confirm`; chấp nhận A-001–A-006 và cho phép bắt đầu Phase 2.

## 1. Kết quả quality gate

| ID | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| G15-01 | Phase 1 là đầu vào đã được phê duyệt | ĐẠT | `docs/01-current-state/phase-1-quality-gate.md` |
| G15-02 | Bao phủ toàn bộ Phase 1–10 theo yêu cầu chủ dự án | ĐẠT | `04-phase-summary.md` |
| G15-03 | Mỗi phase có mục tiêu, deliverable, prerequisite, dependency, role, DoD, risk và success criteria | ĐẠT | Bảng tổng hợp Phase 1–10 |
| G15-04 | Có bảng roadmap tổng hợp | ĐẠT | `00-master-roadmap.md`, `04-phase-summary.md` |
| G15-05 | Có Mermaid dependency flow | ĐẠT | Master roadmap và phase summary |
| G15-06 | Có Mermaid Gantt timeline | ĐẠT | Master roadmap và phase summary |
| G15-07 | Phân biệt công việc tuần tự và song song | ĐẠT | Mục sequencing trong hai tài liệu |
| G15-08 | Bao phủ BA, DE, AE, DataOps, Governance, BI/Analytics, AI/ML preparation | ĐẠT | Workstream, RACI, milestone M00–M17 |
| G15-09 | Có milestone, deliverable/file register và quality gate | ĐẠT | `01-detailed-milestones.md`, `02-deliverable-register.md` |
| G15-10 | Superset và Power BI được coi là lựa chọn có ADR/parity, không tạo hai metric truth | ĐẠT | `03-bi-delivery-strategy.md` |
| G15-11 | Không mặc định phê duyệt Kafka/Spark/Iceberg/Cube/OpenMetadata/GX | ĐẠT | Technology checkpoint và ADR gate |
| G15-12 | Real-data boundary được giữ xuyên roadmap | ĐẠT | Không có runtime plan nào đọc `VDP_Base/dataset/**` |
| G15-13 | Assumption về capacity/scope/BI/access được chủ dự án quyết định | ĐẠT | Chủ dự án chấp nhận A-001–A-006 ngày 16/07/2026 |
| G15-14 | Định vị dự án greenfield độc lập được khóa thành yêu cầu bắt buộc | ĐẠT | DEC-POS-001 và `05-project-positioning.md` |

## 2. Các assumption cần chủ dự án quyết định

| ID | Khuyến nghị mặc định | Tác động nếu thay đổi | Trạng thái |
|---|---|---|---|
| A-001 | Lập kế hoạch theo một người, 15–20 giờ/tuần | Timeline khoảng 50 tuần; full-time có thể nén 24–30 tuần nhưng không bỏ gate | ĐÃ CHẤP NHẬN |
| A-002 | Booking/Operations là vertical slice đầu tiên | Nếu đổi MVP, identity/model/CDC/dashboard critical path phải re-baseline | ĐÃ CHẤP NHẬN |
| A-003 | Dùng MySQL synthetic OLTP để mô phỏng nguồn và CDC; không sao chép real row | Nếu chọn nguồn mô phỏng khác, generator/connector/DDL phải đổi | ĐÃ CHẤP NHẬN |
| A-004 | Chỉ dùng near-real-time CDC cho selected event; nguồn API/file/master dùng batch/incremental | Nếu CDC hóa toàn bộ, cost/toil và service count tăng mạnh | ĐÃ CHẤP NHẬN |
| A-005 | Superset là OSS default; Power BI là lựa chọn bổ sung hoặc thay thế theo ADR | Dual BI yêu cầu source control, deployment, RLS và metric parity test | ĐÃ CHẤP NHẬN |
| A-006 | Marketing ROI/net margin chỉ publish khi Ads/Pancake/ERP cost contract đầy đủ | Nếu access trễ, dùng synthetic contract để build/test nhưng không đưa claim production | ĐÃ CHẤP NHẬN |

## 3. Rủi ro được chấp nhận tạm thời nếu phê duyệt roadmap

- MAP-001–MAP-025 vẫn mở và phải được đóng theo dependency.
- Timeline là baseline capacity, không phải cam kết ngày cứng.
- Tên công nghệ trong roadmap là candidate/POC, không phải quyết định mua hoặc triển khai.
- Một người có thể đội nhiều “mũ vai trò”, nhưng approval quan trọng phải ghi rõ mũ tác giả và mũ reviewer.
- Phase 10 discovery/wireframe có thể chạy sớm, nhưng metric/dashboard chỉ publish sau khi upstream reconciliation đạt.

## 3.1 Quyết định đã được chủ dự án chốt

| ID | Quyết định | Trạng thái |
|---|---|---|
| DEC-POS-001 | Thành phẩm cuối là một Enterprise Data Platform greenfield do chủ dự án tự xây mới. Estate cũ chỉ cung cấp khung tham chiếu về domain/cấu trúc/anti-pattern; dự án không phải migration, replacement, modernization tại chỗ hay “đập đi xây lại” hệ thống cũ. README và portfolio cuối phải truyền đạt đúng định vị này. | ĐÃ XÁC NHẬN |

## 4. Bản ghi quyết định

| Trường | Nội dung cần chủ dự án xác nhận |
|---|---|
| Quyết định | `PHÊ DUYỆT` |
| A-001 | Chấp nhận |
| A-002 | Chấp nhận |
| A-003 | Chấp nhận |
| A-004 | Chấp nhận |
| A-005 | Chấp nhận |
| A-006 | Chấp nhận |
| Cho phép bắt đầu Phase 2 | `CÓ` |
| Nhận xét/điều kiện | Các NFR chưa biết phải được xử lý trong Phase 2; phê duyệt roadmap không phải phê duyệt công nghệ |

## 5. Cách phản hồi ngắn

- `CONFIRM PHASE 1.5` — chấp nhận toàn bộ sáu khuyến nghị và cho phép bắt đầu Phase 2.
- `CONDITIONAL CONFIRM PHASE 1.5: ...` — chấp nhận có điều kiện, ghi rõ assumption cần sửa.
- Hoặc nêu nội dung cần sửa; Phase 1.5 tiếp tục mở.

## 6. Điểm dừng

G1.5 đóng ngày 16/07/2026. Phase 2 được phép bắt đầu. Không chốt stack và không tạo scaffold phụ thuộc công nghệ trước khi G2 đạt và Phase 3 hoàn tất ADR tương ứng.
