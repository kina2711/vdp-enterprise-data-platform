# Độ bao phủ và giới hạn bằng chứng của Phase 1

## 1. Định danh đường cơ sở

- Fingerprint workspace: `MATCH` tại thời điểm đánh giá.
- Tổng số artifact được lập chỉ mục: 1.111.
- Ngày đánh giá: 16/07/2026.
- Catalog nguồn: skill VDP cá nhân hóa tại `skills/vdp-enterprise-data-platform/references/`.
- Script sinh register: `scripts/assessment/build_phase1_registers.py`.

Script chỉ đọc catalog đã được làm sạch, không đọc `VDP_Base/dataset/**`. Đầu ra có thể tái sinh khi fingerprint dự án vẫn khớp đường cơ sở.

## 2. Đối soát độ bao phủ

| Nhóm artifact | Kỳ vọng | Đã đánh giá | Độ bao phủ |
|---|---:|---:|---:|
| File nguồn Airflow DAG | 38 | 38 | 100% kiểm kê và đọc sâu artifact trọng yếu |
| File PostgreSQL DDL | 83 | 83 | 100% kiểm kê và đề xuất xử lý cấu trúc |
| Hồ sơ cấu trúc OLTP extract | 887 | 887 | 100% có đại diện trong catalog |
| Hồ sơ cấu trúc staging extract | 83 | 83 | 100% có đại diện trong catalog |
| Gói Tableau Prep | 7 | 7 | 100% kiểm kê metadata/quy tắc và đọc sâu |
| Node Tableau đã parse | 1.193 | 1.193 | 100% có đại diện trong catalog |
| Quan hệ ứng viên | 166 | 166 | 100% được ghi dưới dạng giả thuyết, không coi là FK đã chứng minh |

## 3. Ý nghĩa thật sự của “100%”

Con số này có nghĩa mọi artifact được cung cấp đều có bản ghi kiểm kê. Nó không có nghĩa mọi nhánh runtime động, chuỗi SQL, object production, consumer hoặc quy tắc nghiệp vụ đều đã được biết đầy đủ. Catalog tĩnh là cơ chế kiểm soát độ bao phủ, không thay thế source authority hoặc bằng chứng runtime.

## 4. Chiến lược đọc trực tiếp

Các file trọng yếu được đọc trực tiếp sau bước kiểm kê, dựa trên blast radius, tần suất chạy, độ nhạy, mức quan trọng với domain, mức trùng lặp và ảnh hưởng hạ nguồn. Phạm vi gồm Menard monolith, Chando order/full/7-day sales, customer dimension, history update, Pancake API/transform, inventory FIFO/pivot, FaceID→Vita, HR→DWH, FTP E-code, card→Vita và metadata đã làm sạch của cả bảy Tableau flow.

## 5. Giới hạn bằng chứng đã biết

| Giới hạn | Hệ quả | Cách xử lý |
|---|---|---|
| Thiếu định nghĩa OLTP view | Không thể khẳng định chính xác join/filter nguồn hoặc tái dựng mapping trung thực | Ghi gap rõ ràng trong `mapping-gap-register.csv` |
| SQL và target động | Parser tĩnh có thể không phân giải tên được dựng lúc runtime | Đánh dấu unknown; truy vết bằng runtime synthetic ở phase sau |
| Chỉ có profile top-100 | Không chứng minh cardinality, uniqueness, phân bố hoặc giá trị hiếm của production | Mọi nhận định key/phân bố chỉ là giả thuyết |
| Chặn `Data/` nhúng trong Tableau | Không biết giá trị Excel/input và một phần ngữ nghĩa lookup | Chỉ đọc metadata; yêu cầu định nghĩa nghiệp vụ hoặc bản synthetic thay thế |
| Không có telemetry production | Không định lượng được sự cố freshness, throughput, cost hoặc capacity | Phải lập NFR và benchmark trước ADR |
| Chưa phỏng vấn stakeholder trong Phase 1 | Diễn giải nghiệp vụ chưa được phê duyệt | Dùng cổng có điều kiện và yêu cầu chủ dự án rà soát |
| Runtime không có dependency trích xuất PDF | Dựa trên catalog tài liệu và tóm tắt domain đã trích xuất, có hash khớp | Ghi rõ provenance; không tự bịa chi tiết chưa thấy |

## 6. Kiểm chứng an toàn dữ liệu

- Không tạo runtime/demo/test asset từ dòng dữ liệu thật.
- Không có giá trị dòng thật trong tài liệu hoặc register Phase 1.
- Không mở file dữ liệu nhúng của Tableau.
- Không sửa file nguồn cũ, DDL, dataset hoặc Tableau package.
- Không lặp lại giá trị credential trong bất kỳ đầu ra nào.

## 7. Lệnh tái sinh register

Chạy từ `C:\PROJECT\VDP_data_pipeline`:

```powershell
python .\vdp-data-pipeline\scripts\assessment\build_phase1_registers.py C:\PROJECT\VDP_data_pipeline
```

Kết quả mong đợi: 38 dòng DAG, 83 dòng DDL, 7 dòng Tableau, 12 nhóm nguồn, 25 mapping gap và 22 rủi ro. Nếu số lượng thay đổi, đường cơ sở dự án đã drift và phải đánh giá lại Phase 1 trước khi tiếp tục sử dụng các disposition.

