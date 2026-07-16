# Phase 5 — Thiết kế Data Modeling

**Mã bộ tài liệu:** VDP-P05-DM  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt tại G5 ngày 16/07/2026  
**Phạm vi:** Chỉ dành cho nền tảng VDP greenfield, synthetic-only  
**Owner:** Principal Data Architect; Analytics Engineering là người thực thi chính

## 1. Kết quả Phase 5

Phase 5 thiết kế một mô hình phân tích thống nhất cho hành trình:

`lead → booking → check-in → thực hiện dịch vụ → bán hàng → thanh toán/cash-in → phân bổ nhân viên → customer/loyalty`

và các luồng liên quan gồm inventory, công nợ, voucher/E-code, service card, marketing, CSKH, nhân sự và target. Mô hình không sao chép cấu trúc 83 bảng staging hay các bảng `daily/full/7days` của hệ thống tham chiếu. Chúng chỉ là bằng chứng để hiểu domain và failure pattern.

Đường cơ sở được đề xuất:

- lakehouse có các contract vật lý `raw → standardized → core → marts → semantic_serving → ml`;
- một sự kiện/canonical fact có thẩm quyền thay cho nhiều bản sao rolling/full;
- star schema theo data product, dùng conformed dimensions và bridge khi quan hệ không phải 1–n;
- grain, business time, processing time, signed measure, correction và reconciliation phải được khai báo trước SQL;
- enterprise identity không dùng số điện thoại làm khóa;
- snapshot chỉ tồn tại khi câu hỏi nghiệp vụ thật sự cần trạng thái “as-of”;
- Superset và Power BI đọc cùng semantic contract, không tự tạo hai phiên bản sự thật.

## 2. Bộ tài liệu

| File | Câu hỏi được trả lời |
|---|---|
| [data-modeling-principles.md](data-modeling-principles.md) | Những invariant nào mọi model phải tuân thủ? |
| [layer-contracts.md](layer-contracts.md) | Mỗi lớp làm gì, không được làm gì, materialize thế nào? |
| [conceptual-enterprise-model.md](conceptual-enterprise-model.md) | Các bounded context và quan hệ nghiệp vụ xuyên hệ thống là gì? |
| [conformed-dimensions.md](conformed-dimensions.md) | Dimension dùng chung, key, lịch sử và PII được quản trị ra sao? |
| [fact-catalog.md](fact-catalog.md) | Danh mục fact, grain, loại fact, measure và date role là gì? |
| [grain-key-time-matrix.csv](grain-key-time-matrix.csv) | Machine-readable contract cho grain/key/time của asset trọng yếu |
| [customer-identity-model.md](customer-identity-model.md) | Customer 360 tránh false merge/split và hỗ trợ merge/unmerge thế nào? |
| [scd-and-history-policy.md](scd-and-history-policy.md) | Khi nào dùng SCD, event history, snapshot hoặc current-state? |
| [cdc-incremental-and-late-data.md](cdc-incremental-and-late-data.md) | CDC, duplicate, delete, late event, replay và backfill được xử lý thế nào? |
| [daily-table-redesign.md](daily-table-redesign.md) | Các pattern daily/full/7days/backup/tmp/pivot được thay bằng gì? |
| [domain-marts.md](domain-marts.md) | Mart nào phục vụ quyết định nào và phụ thuộc fact/dimension nào? |
| [partition-retention-performance.md](partition-retention-performance.md) | Partition, file, retention, compaction và query performance ra sao? |
| [reconciliation-framework.md](reconciliation-framework.md) | Làm sao chứng minh source → core → mart không mất hoặc nhân bản dữ liệu? |
| [naming-conventions.md](naming-conventions.md) | Quy ước schema/model/column/key/time/status là gì? |
| [ai-ready-data-model.md](ai-ready-data-model.md) | Curated/feature-ready dataset được chuẩn bị mà không gây leakage thế nào? |
| [model-requirements-traceability.csv](model-requirements-traceability.csv) | Requirement/risk/gap → model/control/test/owner |
| [phase-5-quality-gate.md](phase-5-quality-gate.md) | Điều kiện nghiệm thu và các quyết định D5 cần phê duyệt |

## 3. Ranh giới quyết định

### Đã quyết định ở Phase 5

- Kiểu fact, grain chuẩn, date roles, key strategy, layer direction và nguyên tắc reconciliation.
- Cấu trúc canonical cho identity, booking, sale, payment, inventory, service card và loyalty.
- Pattern thay thế bảng daily/full/7days và vị trí hợp lệ của snapshot.

### Chưa được phép coi là “đã xác nhận nghiệp vụ”

- Công thức cash-in allocation, service wage và employee credit.
- Quy tắc liên kết refund với giao dịch gốc khi source thiếu khóa.
- Attribution booking/lead/campaign, cost allocation, consolidated internal sale.
- Ngưỡng churn/6C, loyalty tier, service-card recovery và voucher settlement.
- Source authority, production volume/SLA, retention pháp lý và column-level STM.

Những nội dung này vẫn mang `PROPOSED`/`BLOCKED_BY_OWNER` trong contract cho tới Phase 8 hoặc owner sign-off. Phase 5 không biến inference thành fact.

## 4. Điều không được thực hiện trong Phase 5

- Không đọc, copy, import hoặc đưa dòng dữ liệu thật từ `VDP_Base/dataset/**` vào thiết kế, test hay ví dụ.
- Không viết model runtime hoặc tự scaffold toàn bộ source tree.
- Không tuyên bố physical DDL cuối cùng khi NFR, source key/type và retention còn mở.
- Không dùng Tableau output hoặc tên bảng legacy làm source of truth.
- Không tạo dashboard formula cục bộ.

## 5. Trạng thái chuyển tiếp

G5 đã được phê duyệt. Phase 6 được phép thiết kế governance controls; các rule `BLOCKED_BY_OWNER` không tự động trở thành business truth.
