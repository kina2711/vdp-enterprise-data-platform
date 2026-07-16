# Cổng chất lượng Phase 1

**Cổng:** G1 — Đánh giá hiện trạng  
**Kết quả đánh giá:** `ĐẠT`  
**Trạng thái phê duyệt:** `ĐÃ PHÊ DUYỆT`  
**Ngày phê duyệt:** 16/07/2026  
**Quyết định:** Chủ dự án xác nhận `Confirm`; cho phép bắt đầu Phase 1.5.

## 1. Kết quả cổng

Đánh giá kỹ thuật đáp ứng yêu cầu về độ bao phủ bằng chứng và hướng xử lý artifact. Chủ dự án đã phê duyệt cổng. Các định nghĩa nguồn còn thiếu và business rule chưa có authority vẫn là gap mở; quyết định phê duyệt không biến chúng thành fact.

## 2. Checklist Definition of Done

| ID | Yêu cầu | Kết quả | Bằng chứng / ghi chú |
|---|---|---|---|
| G1-01 | Xác minh định danh và drift của dự án | ĐẠT | Fingerprint workspace trả về `MATCH` |
| G1-02 | Mọi file được cung cấp đều có đại diện trong catalog bằng chứng | ĐẠT | 1.111 artifact được lập chỉ mục |
| G1-03 | 38 DAG có nguồn, đích, schedule/load behavior, risk và disposition | ĐẠT | `dag-disposition.csv`, `load-semantics-matrix.csv` |
| G1-04 | DAG trọng yếu được đọc ở mức source, không chỉ catalog | ĐẠT | `critical-artifact-assessment.md` |
| G1-05 | 83 DDL có đánh giá cấu trúc và hướng xử lý | ĐẠT | `ddl-table-disposition.csv` |
| G1-06 | Alignment và drift giữa DDL/staging được ghi nhận | ĐẠT | Năm trường hợp mismatch cụ thể trong assessment/register |
| G1-07 | 7 Tableau flow có hướng di chuyển quy tắc | ĐẠT | `tableau-rule-migration-register.csv` |
| G1-08 | Luồng logic, layer bị trộn, biên tin cậy và failure boundary được mô tả | ĐẠT | `current-state-data-flow.md` |
| G1-09 | Mapping nguồn còn thiếu không bị trình bày như fact | ĐẠT | `mapping-gap-register.csv` gồm 25 mục |
| G1-10 | Đã đánh giá strengths, weaknesses, gaps, bottlenecks, scalability, maintainability, observability, security, governance và cost | ĐẠT | `current-state-assessment.md` |
| G1-11 | Rủi ro trọng yếu có owner và hướng xử lý | ĐẠT | `risk-register.csv` và `.md` gồm 22 mục |
| G1-12 | Không phê duyệt stack công nghệ khi chưa có NFR/ADR | ĐẠT | Kiến trúc ban đầu được phản biện, chưa được chấp thuận |
| G1-13 | Không sao chép/import/tái sử dụng dataset thật | ĐẠT đối với đầu ra Phase 1 | Chỉ dùng bằng chứng cấu trúc đã làm sạch |
| G1-14 | Không ghi giá trị credential vào đầu ra | ĐẠT đối với đầu ra Phase 1 | Chỉ ghi nhận sự tồn tại, không ghi giá trị |
| G1-15 | Business owner xác nhận cách diễn giải nghiệp vụ | ĐẠT Ở MỨC CỔNG | Chủ dự án xác nhận Phase 1 ngày 16/07/2026; rule chi tiết vẫn cần owner ở phase BA |
| G1-16 | Source view/target động còn thiếu được bổ sung hoặc chấp nhận thành backlog | ĐẠT Ở MỨC CỔNG | Các gap được chấp nhận tiếp tục theo dõi trong `mapping-gap-register.csv` |
| G1-17 | Credential bị lộ đã được thu hồi/luân chuyển | HÀNH ĐỘNG KIỂM SOÁT CÒN MỞ | Không thể chứng minh chỉ bằng phân tích repository |

## 3. Nội dung chủ dự án cần rà soát

### 3.1 Xác nhận hoặc chỉnh lại cách diễn giải

- Vertical journey chính là lead/booking → FaceID/check-in → service → sale → payment/cash-in → employee allocation → customer/loyalty.
- Refund/cancellation làm thay đổi first purchase, revenue, customer lifecycle và funnel semantics.
- Cash-in, booked revenue, order value, collected amount và employee-attributed revenue là các metric khác nhau.
- Service card, voucher, E-code, consignment/cross-sell, renewal và grade cần quy tắc vòng đời có effective date.
- Không được join identity khách hàng/nhân viên chỉ bằng identifier tiện lợi nếu chưa có survivorship/match policy.
- Có thể redesign bảng daily/full/7-day/pivot sau khi chứng minh consumer parity.

### 3.2 Chấp nhận là unknown hoặc giao bằng chứng để đóng gap

- SQL và join/filter của OLTP view.
- Source authority và grain cho từng entity trọng yếu.
- Hành vi update/delete/late arrival.
- Cơ sở nghiệp vụ của calculation Tableau/Excel, bao gồm ratio, percentage và date rule chưa giải thích.
- NFR production và năng lực vận hành.
- Consumer hạ nguồn và ràng buộc retirement.
- Access Ads/Pancake/ERP, attribution và cost allocation.

## 4. Bản ghi quyết định đề xuất

Điền một trạng thái vào bảng và bổ sung nhận xét.

| Trường | Ý kiến chủ dự án |
|---|---|
| Quyết định | `PHÊ DUYỆT` |
| Ngày quyết định | 16/07/2026 |
| Assumption được chấp nhận | Chấp nhận assessment làm đường cơ sở; không nâng unknown thành fact |
| Nội dung phải sửa | Không có nội dung sửa được nêu tại thời điểm phê duyệt |
| Gap ID được giao đóng | MAP-001 đến MAP-025 tiếp tục được quản lý theo owner đề xuất |
| Owner/ngày xử lý security | Còn mở; ưu tiên R-001, R-002 và R-023 trước implementation |
| Cho phép bắt đầu Phase 1.5 | `CÓ` |

## 5. Ý nghĩa quyết định

- **PHÊ DUYỆT:** Bản đánh giá phản ánh đúng hiện trạng; các điểm chưa biết được chấp nhận dưới dạng backlog có theo dõi; có thể bắt đầu Phase 1.5.
- **PHÊ DUYỆT CÓ ĐIỀU KIỆN:** Bản đánh giá đủ dùng nhưng điều kiện phải có owner, hạn và bằng chứng đóng; chỉ bắt đầu Phase 1.5 khi chủ dự án ghi rõ `CÓ`.
- **TRẢ LẠI ĐỂ SỬA:** Phase 1 tiếp tục mở. Sửa nội dung sai/thiếu và chạy lại cổng.

## 6. Điểm dừng

Phase 1 đóng sau quyết định ngày 16/07/2026. Phase 1.5 được phép bắt đầu. Target architecture, technology ADR và implementation vẫn chưa được phép đi trước roadmap và các cổng tương ứng.
