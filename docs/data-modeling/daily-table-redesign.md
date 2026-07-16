# Thiết kế lại Daily / Full / 7days / Backup / Workspace

## 1. Vì sao các bảng này tồn tại

Từ hiện trạng có thể suy luận chúng là workaround cho một hoặc nhiều vấn đề: source không CDC, muốn giảm tải, correction window, report cần current snapshot, full recovery, thiếu history/SCD, Tableau cần bảng phẳng, hoặc Airflow cần workspace join. Đây là lý do kỹ thuật hợp lý trong bối cảnh cũ nhưng không phải target data model.

## 2. Disposition theo pattern

| Pattern hiện tại | Nguyên nhân thường gặp | Target pattern | Giữ bảng vật lý? |
|---|---|---|---|
| `*_daily` bản sao transaction | Refresh cho báo cáo/ngày | canonical incremental event/transaction fact + date filter | Không |
| `*_7days` | correction window | incremental MERGE có watermark/lateness policy | Không |
| `*_full` | recovery hoặc truth copy | one canonical fact; full rebuild là runbook | Không |
| `*_history` | thiếu SCD/event | event ledger hoặc SCD2 có contract | Chỉ nếu đúng history grain |
| `*_backup` | rollback thủ công | object-store snapshot/version + platform backup/restore | Không |
| `tmp_*`, `*_pre_join`, `*_before_join` | workspace | dbt intermediate private/ephemeral/transient | Không publish |
| `*_pivot` | BI consumption | semantic measure hoặc thin serving view | Chỉ materialize khi benchmark |
| `raw_*` trong staging | layer trộn | raw contract riêng, restricted | Có ở raw, không ở staging |
| destructive current dimension | đơn giản hóa load | SCD/current view từ versions | Không destructive reload |

## 3. Các daily snapshot hợp lệ

Daily không bị cấm như một cadence; bị cấm khi là tên workaround không khai báo grain. Các snapshot hợp lệ:

- `fct_receivable_snapshot_daily`: công nợ/customer-document-currency ở close of business;
- `fct_inventory_position_snapshot`: item-location-owner-lot tại snapshot instant;
- có thể thêm capacity/appointment slot snapshot nếu Operations cần trả lời “tại thời điểm lập kế hoạch đã nhìn thấy gì”;
- loyalty liability snapshot chỉ khi Finance cần close/reporting và ledger query không đáp ứng SLO.

Mỗi snapshot phải có snapshot instant/timezone, semi-additive rule, source ledger, restatement window và reconciliation equation.

## 4. Ví dụ Chando sale full/7days

Hai pipeline được thay bằng:

1. `raw` change/API extract có stable cursor;
2. `stg_chando__sale_order_line` chuẩn hóa source row/version;
3. `fct_sale_line` canonical signed economic line;
4. `fct_return_line` liên kết line gốc;
5. aggregate ngày/tháng là query/materialized aggregate từ fact;
6. backfill full là tham số range trong runbook, không phải second truth table.

## 5. Ví dụ customer daily

Truncate/reload customer mỗi ngày bị thay bằng source versions → identity crosswalk → `dim_customer_history` → current view. Grade/segment dùng effective rule/as-of, không dùng `CURRENT_DATE` âm thầm.

## 6. Retirement gate

Một legacy-inspired asset chỉ được loại khỏi migration mapping khi:

- consumer và business purpose được inventory;
- target fact/mart/metric đã map;
- synthetic parity scenario và control totals pass;
- freshness/performance đạt SLO;
- owner duyệt khác biệt có chủ đích;
- rollback/replay path tồn tại.

Vì đây là hệ thống greenfield, “retirement” ở đây là disposition thiết kế của nguồn tham chiếu, không phải hành động tắt hay thay thế hệ thống doanh nghiệp nào.

