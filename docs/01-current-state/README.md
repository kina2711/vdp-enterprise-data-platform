# Phase 1 — Đánh giá hiện trạng

**Dự án:** VDP Enterprise Data Platform  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt ngày 16/07/2026  
**Cổng quyết định:** `ĐẠT`; được phép bắt đầu Phase 1.5

## Mục đích

Thư mục này là đầu ra có thể kiểm toán của Phase 1. Tài liệu mô tả hệ thống VDP hiện có đang làm gì, nội dung nào được quan sát trực tiếp, nội dung nào là suy luận, nội dung nào còn chưa biết, và từng di sản nên được giữ lại, viết lại, tách, hợp nhất, thay thế hay loại bỏ.

Đây chưa phải quyết định kiến trúc đích. Kafka, Spark, Iceberg, Cube, Superset, Power BI, Airflow, Dagster, dbt và các ứng viên khác vẫn phải được đánh giá theo yêu cầu nghiệp vụ, NFR, ADR và bằng chứng thử nghiệm ở các phase sau.

## Thứ tự đọc đề xuất

1. [current-state-assessment.md](current-state-assessment.md) — đánh giá tổng quan và chi tiết.
2. [current-state-data-flow.md](current-state-data-flow.md) — luồng logic hiện tại, biên tin cậy và tình huống lỗi.
3. [critical-artifact-assessment.md](critical-artifact-assessment.md) — kết quả đọc sâu các file có ảnh hưởng nghiệp vụ hoặc kỹ thuật lớn nhất.
4. [evidence-coverage.md](evidence-coverage.md) — độ bao phủ, từ vựng bằng chứng, giới hạn và khả năng tái lập.
5. [phase-1-quality-gate.md](phase-1-quality-gate.md) — Definition of Done và cổng phê duyệt.
6. Các sổ đăng ký có cấu trúc ở phần dưới.

## Các sổ đăng ký

| Tài liệu | Phạm vi | Mục đích sử dụng |
|---|---:|---|
| `source-system-register.yaml` | 12 nhóm nguồn logic | Ghi nhận thẩm quyền nguồn, hành vi thay đổi, độ nhạy và ownership chưa rõ |
| `dag-disposition.csv` | 38/38 file DAG | Trách nhiệm hiện tại, nguồn/đích, phát hiện tĩnh và hướng xử lý |
| `load-semantics-matrix.csv` | 38/38 file DAG | Ngữ nghĩa tải full/rolling/incremental/API/file/reverse ETL |
| `ddl-table-disposition.csv` | 83/83 file DDL | Điểm yếu schema, grain dự kiến, vai trò hiện tại và hướng phân lớp đích |
| `tableau-rule-migration-register.csv` | 7/7 flow | Vai trò flow, nhóm quy tắc, đích di chuyển và trạng thái kiểm chứng |
| `mapping-gap-register.csv` | 25 khoảng trống | Định nghĩa nguồn bị thiếu, quy tắc chưa rõ, owner và bằng chứng đóng gap |
| `risk-register.csv` | 22 rủi ro | Xác suất, tác động, biện pháp, owner đề xuất và trạng thái |
| [risk-register.md](risk-register.md) | Tóm tắt 22 rủi ro | Thứ tự ưu tiên và phương án xử lý dành cho người đọc |

## Cam kết an toàn dữ liệu

- `VDP_Base/dataset/**` vẫn là dữ liệu thật chỉ dùng để tham chiếu.
- Không có giá trị dòng dữ liệu nào được sao chép vào các đầu ra này.
- Thống kê cấu trúc lấy từ catalog đã được làm sạch của skill dự án.
- Không mở tài nguyên `Data/` nhúng trong Tableau.
- Không ghi lại giá trị credential tìm thấy trong code cũ. Credential phải được coi là đã lộ và cần thu hồi/luân chuyển.

## Quy tắc cổng phase

Phase 1 đã được chủ dự án xác nhận ngày 16/07/2026. Các điểm chưa biết vẫn được quản lý trong `mapping-gap-register.csv`; việc phê duyệt Phase 1 không biến các giả thuyết đó thành sự thật đã xác nhận. Phase 1.5 được phép bắt đầu.
