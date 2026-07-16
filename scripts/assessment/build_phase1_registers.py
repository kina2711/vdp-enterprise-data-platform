#!/usr/bin/env python3
"""Sinh register Phase 1 có thể tái lập từ catalog VDP đã được làm sạch.

Script tuyệt đối không mở file trong VDP_Base/dataset. Nguồn đọc duy nhất là
catalog Markdown đã khóa theo dự án cùng tên file/metadata do người dùng cung cấp.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any


def sections(path: Path, suffix: str) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    result: dict[str, str] = {}
    for block in re.split(r"(?m)^## ", text):
        first = block.splitlines()[0].strip() if block.splitlines() else ""
        if first.lower().endswith(suffix):
            result[first] = block
    return result


def meta(block: str, pattern: str, default: str = "") -> str:
    match = re.search(pattern, block, re.I | re.M)
    return match.group(1).strip() if match else default


def findings(block: str) -> list[str]:
    marker = re.search(r"(?s)### Findings\s+(.*)$", block)
    if not marker:
        return []
    return re.findall(r"(?m)^- (.+)$", marker.group(1))


VI_HEADERS = {
    "artifact_path": "duong_dan_artifact", "sha256": "sha256", "dag_ids": "dag_ids",
    "schedule": "lich_chay", "domain": "domain", "current_responsibility": "trach_nhiem_hien_tai",
    "sources_observed": "nguon_da_quan_sat", "targets_observed": "dich_da_quan_sat",
    "current_load_pattern": "load_pattern_hien_tai", "static_findings": "phat_hien_tinh",
    "target_state_disposition": "huong_xu_ly", "target_state_pattern": "mau_hinh_dich_de_xuat",
    "assessment_rationale": "ly_do_danh_gia", "confidence": "muc_tin_cay",
    "drift_status": "trang_thai_drift", "evidence": "bang_chung", "table": "bang",
    "column_count": "so_cot", "index_count": "so_index", "grant_count": "so_grant",
    "explicit_constraint_observed": "constraint_ro_rang_da_quan_sat",
    "privacy_columns_flag": "co_cot_can_phan_loai_rieng_tu",
    "generic_type_flag": "co_kieu_du_lieu_chung_qua_rong", "current_findings": "phat_hien_hien_tai",
    "node_count": "so_node", "input_count": "so_input", "output_count": "so_output",
    "logic_node_count": "so_node_logic", "embedded_data_status": "trang_thai_du_lieu_nhung",
    "catalog_findings": "phat_hien_catalog", "gap_id": "gap_id", "severity": "muc_do",
    "subject": "chu_de", "observed_gap": "khoang_trong_da_quan_sat", "impact": "tac_dong",
    "proposed_owner": "owner_de_xuat", "status": "trang_thai", "risk_id": "risk_id",
    "category": "nhom", "risk": "rui_ro", "probability": "xac_suat", "mitigation": "bien_phap",
}


VI_REPLACEMENTS = [
    ("Hard-coded credential fallback", "Có credential fallback hard-coded"),
    ("Hard-coded IP address", "Có địa chỉ IP hard-coded"),
    ("Wall-clock time used; verify Airflow data-interval determinism", "Dùng wall-clock; cần kiểm chứng tính deterministic của Airflow data interval"),
    ("SELECT * creates schema-drift/coupling risk", "SELECT * tạo rủi ro schema drift và coupling"),
    ("Full destructive refresh pattern", "Có pattern destructive full refresh"),
    ("Positional INSERT without explicit columns", "INSERT theo vị trí, không khai báo cột rõ"),
    ("File-based secret/config dependency", "Phụ thuộc secret/config dạng file"),
    ("External API call requires timeout/retry/rate-limit review", "Gọi external API; cần rà soát timeout/retry/rate limit"),
    ("OFFSET pagination can become slow or inconsistent", "OFFSET pagination có thể chậm hoặc không nhất quán"),
    ("Contains columns requiring privacy classification", "Có cột cần phân loại quyền riêng tư"),
    ("Generic/wide source typing on", "Có kiểu dữ liệu source chung/quá rộng trên"),
    ("columns", "cột"), ("column", "cột"),
    ("No explicit primary/table constraint parsed", "Không parse được primary/table constraint rõ ràng"),
    ("Contains 1 blocked embedded data file(s)", "Có 1 file dữ liệu nhúng bị chặn"),
    ("High-complexity Tableau transformation graph", "Đồ thị transformation Tableau có độ phức tạp cao"),
    ("No catalog pattern finding; manual review still required", "Catalog không phát hiện pattern; vẫn cần rà soát thủ công"),
    ("No catalog pattern finding; constraints and semantics still require authority validation", "Catalog không phát hiện pattern; constraint và semantics vẫn cần source authority xác nhận"),
    ("observed+inferred", "đã_quan_sát+suy_luận"),
    ("observed+recommended", "đã_quan_sát+khuyến_nghị"),
    ("MATCH baseline", "KHỚP_baseline"),
    ("current source deep-read where critical", "đọc sâu source hiện tại đối với artifact trọng yếu"),
    ("staging structural profile when matched", "structural profile staging khi có bản khớp"),
    ("flow metadata only", "chỉ dùng metadata của flow"),
    ("<none/dynamic>", "<không có/động>"), ("<none>", "<không có>"),
    ("<not statically resolved>", "<không phân giải được bằng phân tích tĩnh>"),
    ("Full refresh", "Refresh toàn bộ"), ("Daily table", "Bảng daily"),
    ("Aggregate ", "Tổng hợp "), ("Publish ", "Xuất bản "),
    ("Critical master data", "Master data trọng yếu"),
    ("Operational serving contract", "Contract serving vận hành"),
    ("Standardized/fact/dimension model", "Model chuẩn hóa/fact/dimension"),
    ("Source input", "Input nguồn"),
]


def viet_hoa_gia_tri(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    exact = {
        "rewrite": "viết_lại", "replace": "thay_thế", "split": "tách",
        "merge": "hợp_nhất", "retire": "loại_bỏ", "open": "đang_mở",
        "yes": "có", "no": "không", "yes/parser-observed": "có/parser_quan_sát",
        "no/static-pattern": "không/theo_pattern_tĩnh",
    }
    if value in exact:
        return exact[value]
    for source, target in VI_REPLACEMENTS:
        value = value.replace(source, target)
    return value


def write_csv_vi(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    vi_fields = [VI_HEADERS.get(field, field) for field in fieldnames]
    vi_rows = [
        {VI_HEADERS.get(key, key): viet_hoa_gia_tri(value) for key, value in row.items() if key in fieldnames}
        for row in rows
    ]
    write_csv(path, vi_fields, vi_rows)


def write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


DAG_ASSESSMENT: dict[str, tuple[str, str, str, str, str, str]] = {
    "chando_ingestion_partner_product.py": ("Khách hàng/Sản phẩm", "Trích xuất master đối tác và sản phẩm Chando từ các join Odoo/ECS", "Thay thế full hằng ngày", "rewrite", "Model khách hàng/sản phẩm chuẩn hóa theo nguồn, đồng bộ master incremental", "Đọc full master; có PII; schema đặc thù nguồn được hợp nhất trong Python"),
    "chando_ingestion_sale_order.py": ("Bán hàng/E-commerce", "Trích xuất order, fulfillment và return liên kết của Chando", "Mỗi 20 phút; xóa toàn target; phân trang OFFSET trên toàn lịch sử", "replace", "Order/return event fact theo incremental hoặc CDC", "Reload không giới hạn mỗi 20 phút; rủi ro OFFSET; phải governance return linkage"),
    "chando_ingestion_sale_trans_7days.py": ("Bán hàng", "Dựng sales line Chando cho cửa sổ bảy ngày", "Mỗi giờ; destructive rebuild bảy ngày", "merge", "Một signed sales fact incremental dùng chung", "Trùng logic full; cửa sổ wall-clock; rủi ro OFFSET và bảo trì hai nơi"),
    "chando_ingestion_sale_trans_full.py": ("Bán hàng", "Dựng toàn bộ lịch sử sales Chando từ e-commerce và POS", "Hằng ngày; destructive reload toàn lịch sử", "replace", "Một signed sales/return fact incremental", "Gần trùng code 7 ngày; full reload và OFFSET không scale"),
    "chando_ingestion_stock_item.py": ("Tồn kho", "Trích xuất vị thế tồn Chando theo sản phẩm/địa điểm", "Refresh theo hình dạng source hằng ngày", "rewrite", "Current stock state và periodic snapshot có governance khi cần", "Stock position trộn với source shape; ownership và snapshot time ngầm định"),
    "chando_purchase_order_ingestion.py": ("Mua hàng/Tồn kho", "Dựng extract báo cáo purchase order", "Extract nhiều bảng hằng ngày", "rewrite", "Fact header/line/receipt của purchase order với state incremental", "Reporting transform bị gắn với ingestion; cần xác nhận source authority và receipt grain"),
    "chando_stock_aging_fifo.py": ("Tồn kho", "Tính FIFO stock aging cho Chando/Shopee", "Full analytical rebuild hằng ngày", "rewrite", "Inventory-aging mart có governance từ movement/lot fact", "FIFO business logic nằm trong Python ingestion và overwrite serving table"),
    "chando_stock_shopee_pivot.py": ("Tồn kho/BI", "Pivot FIFO aging thành cột báo cáo", "Delete/reload hằng ngày sau aging", "retire", "Semantic view hoặc presentation BI trên inventory-aging mart", "Pivot vật lý lặp presentation logic và tạo thêm bề mặt reconciliation"),
    "chando_voucher_f3_cm.py": ("Voucher/Khách hàng/Bán hàng", "Dựng funnel voucher xuyên Chando/F3", "SQL mart theo lịch với bảng pair tạm", "rewrite", "Voucher lifecycle/conversion fact với mapping được governance", "DWH output thiếu DDL; grain của bảng tạm và cross-domain chưa rõ"),
    "dag_insert.py": ("Nhân sự/Chỉ tiêu", "Nạp thủ công CSV chỉ tiêu nhân viên", "Nạp file thủ công/không schedule", "replace", "File ingestion có manifest và governance", "Provenance, schema version và duplicate behavior chưa được kiểm soát"),
    "facial_sales_to_vita.py": ("Vận hành/FaceID/Reverse ETL", "Ingest FaceID, match với customer sales rồi publish downstream", "Mỗi hai giờ; API lookback bốn ngày; overwrite downstream theo tháng", "split", "FaceID event ingestion + reconciliation mart an toàn identity + reverse ETL có contract", "Match bằng phone, special date rule hard-coded, dynamic target và lan truyền PII"),
    "marketing_transform.py": ("Marketing", "Transform bảng marketing theo metadata", "Hành vi động; static analysis chưa phân giải target", "rewrite", "Source adapter có contract và marketing staging model rõ", "Không thể audit tĩnh source/target, grain và transformation"),
    "n8n_customer_grade_revenue.py": ("Khách hàng/Loyalty/Tự động hóa", "Dựng customer grade/revenue summary cho N8N", "Destructive summary refresh", "replace", "Customer-segment data product có version hoặc idempotent event feed", "Thiếu consumer contract, effective grade date và replay semantics"),
    "pancake_data_transform.py": ("CRM/Marketing", "Chuyển page contact Pancake thành contact record", "Đọc full source hằng ngày rồi upsert", "rewrite", "Model chuẩn hóa contact/lead incremental", "Đọc mọi page đã lưu; identity/phone/booking field thiếu governed semantics"),
    "pancake_ingest_crm_api.py": ("CRM/Marketing", "Ingest Pancake CRM contact cho nhiều brand", "Hằng ngày; active code chỉ lấy API page đầu", "rewrite", "API ingestion theo cursor/checkpoint và managed secret", "Hard-coded credential; chỉ page đầu; alternative state logic bị comment"),
    "pancake_message_dwh.py": ("CSKH/Marketing", "Aggregate Pancake message thành báo cáo ngày", "Full refresh aggregate vật lý hằng ngày", "replace", "Message/conversation event bất biến và daily semantic aggregate incremental", "Daily table che conversation grain và late-message handling"),
    "staging_dim_customer.py": ("Khách hàng/Loyalty", "Rebuild góc nhìn customer Menard kèm grade, CRM branch và PIC", "Truncate/reload hằng ngày; grade rule dùng CURRENT_DATE", "rewrite", "Governed customer identity và current/SCD dimension", "PII; không tái lập theo current-date; phone/customer identity và grade history chưa governance"),
    "staging_dim_product.py": ("Sản phẩm", "Lọc và nạp sản phẩm chuẩn hóa vào DWH dimension", "Destructive dimension rebuild", "rewrite", "Conformed product dimension có version cho inclusion/E-code rule", "Business inclusion filter nằm trong orchestration code"),
    "stg_db_ingestion_dukienthanhtoannovay.py": ("Tài chính/Khoản vay", "Nạp lịch dự kiến thanh toán khoản vay", "Thay thế full hằng ngày", "rewrite", "Loan schedule fact incremental có as-of/version semantics", "Source authority, key và correction/history behavior đang ngầm định"),
    "stg_excel_ingestion_dinhbien_kvp.py": ("Nhân sự/Kế hoạch", "Nạp định biên KVP từ Excel và tạo cấu trúc DWH", "Thay thế full file hằng ngày", "replace", "Planning-file ingestion có governance và transformation model", "Phụ thuộc schema thủ công, filename/version và wall-clock"),
    "stg_excel_ingestion_dinhbien_shop.py": ("Nhân sự/Kế hoạch", "Nạp định biên shop từ Excel", "Transform file hằng ngày", "replace", "Planning-file ingestion có governance", "Thiếu manual source authority và reproducibility"),
    "stg_excel_ingestion_itemecode.py": ("Sản phẩm/Voucher", "Tải latest FTP Excel và rebuild E-code mapping", "Hằng ngày; xóa local folder; chọn latest file; truncate target", "replace", "E-code master contract có version và effective date", "Critical master data chưa governance; destructive landing cleanup và latest file không tái lập"),
    "stg_excel_ingestion_kh_doanhso_kh.py": ("Bán hàng/Kế hoạch", "Nạp chỉ tiêu doanh số shop từ Excel", "Nạp full file hằng ngày", "replace", "Target-plan input có version, manifest và approval", "Plan version/effective period/provenance chưa rõ"),
    "stg_excel_ingestion_muctieunhanvien.py": ("Nhân sự/KPI bán hàng", "Nạp chỉ tiêu nhân viên và bảng chỉ tiêu dẫn xuất", "Refresh source và derived table hằng ngày", "split", "Governed target source và dbt target model", "Ingestion và business transformation bị coupling"),
    "stg_execel_ingestion_caykinhdoanh.py": ("Tổ chức/Bán hàng", "Nạp cây kinh doanh từ Excel", "Thay thế full hằng ngày", "replace", "Organization hierarchy có governance và effective date", "Ownership/version thủ công và destructive refresh"),
    "stg_menard_partner_daily.py": ("Khách hàng", "Legacy daily partner extraction của Menard", "Full delete/insert hằng ngày bằng SELECT *", "retire", "Được thay bởi một customer-master ingestion contract", "Trùng customer path; positional insert và schema coupling"),
    "stg_menard_pipeline.py": ("Menard xuyên domain", "Monolithic Oracle/Booking ingestion, daily-to-full fact build và correction", "Mỗi 15 phút trừ giờ 01:00; trộn full, daily overwrite và rolling history", "split", "Pipeline theo source contract và transformation/data product riêng", "Blast radius lớn nhất; fallback secret; wall-clock; quét lặp 10 năm; trộn commit và business SQL"),
    "stg_menard_update_his.py": ("Bán hàng/Tồn kho/Doanh thu", "Áp dụng refresh Oracle change-history một ngày vào bảng full", "Overwrite T-1 hằng ngày bằng wall-clock", "replace", "CDC hoặc deterministic incremental correction/backfill", "Không phải CDC thật; thiếu source-view semantics và delete history"),
    "stg_vita_branch_code_sync.py": ("Tổ chức/Reverse ETL", "Publish branch code từ DWH sang Vita staging", "Full refresh", "rewrite", "Branch-master contract có version và idempotent publication", "SELECT * và ownership/version của reverse feed đang ngầm định"),
    "vita_business_team_to_dwh.py": ("Tổ chức/Vita", "Lấy business-team grouping từ Vita", "Nạp dynamic target", "rewrite", "API/table contract rõ và organization model chuẩn hóa", "Dynamic target ngăn static lineage"),
    "vita_card_customer_ingestion.py": ("Service card/Vita", "Đồng bộ customer/service-card với Vita", "Positional operational feed", "rewrite", "Service-card contract và idempotent reverse ETL", "Positional write; source-of-truth/conflict policy chưa rõ"),
    "vita_revenue_grade_ingestion.py": ("Khách hàng/Loyalty/Vita", "Publish customer revenue/grade sang Vita", "Positional operational feed", "rewrite", "Grade data product/feed có effective date", "Rủi ro grade/date semantics, replay và positional insert"),
    "vita_risk_customer_ingestion.py": ("Khách hàng/Loyalty/Vita", "Publish danh sách risk customer sang Vita", "Operational summary feed", "rewrite", "Segment theo rule có version, action và expiry contract", "Risk rule/ownership chưa rõ; dễ tạo predictive claim không có bằng chứng"),
    "vita_statistic_customer_ingestion.py": ("Khách hàng/Loyalty/Vita", "Publish customer statistics sang Vita", "Operational summary feed", "rewrite", "Customer metric data product có governance", "Thiếu metric definition, idempotency và consumer contract"),
    "vmt_card_trans_for_vita.py": ("Service card/Khách hàng/Vita", "Aggregate F3 card transaction và nested customer/item history", "Delete/rebuild hằng ngày", "replace", "Append-only service-card event và current entitlement view", "Nested full-history payload không phải event stream và có duplicate side-effect risk"),
    "vmt_employee_shift_attendance.py": ("Nhân sự/Chấm công", "Ingest shift rule và attendance API", "Destructive refresh hằng ngày", "rewrite", "Shift rule có version và attendance event incremental", "Hard-coded fallback, API reliability và dữ liệu nhân viên nhạy cảm"),
    "vmt_hrm_employee_to_dwh.py": ("Nhân sự/Tổ chức/Reverse ETL", "Hợp nhất nhân viên HR Odoo/ERP, contract/transfer rồi publish Vita/Booking", "Mỗi bốn giờ; drop/create/truncate downstream", "split", "HR ingestion + conformed employee identity + reverse ETL có contract", "Duplicate function; PII; destructive downstream sync và thiếu conflict contract"),
    "vmt_loan_detail_dwh.py": ("Tài chính/Khoản vay", "Discover và nạp FAST/loan detail cùng agency", "Discover source table động hằng ngày", "rewrite", "Finance source contract rõ, có version và incremental load", "Hard-coded fallback và dynamic lineage/source authority"),
}


TABLEAU_ASSESSMENT: dict[str, tuple[str, str, str, str, str]] = {
    "Backup_DWH.tfl": ("Publish xuyên domain", "Flow backup/migration rộng từ staging tới extract", "replace", "Chuyển transformation vào dbt/mart và publish BI dataset có governance", "Lặp trách nhiệm Data Engineering; 30 output và blast radius cao"),
    "Daily Sale and Customer.tflx": ("Khách hàng/Loyalty/Bán hàng", "Customer 360, ngày mua, promotion/birthday/app và service-card conversion", "rewrite", "Di chuyển từng rule vào customer/sales mart và semantic metric", "Logic TODAY/FIXED, rủi ro first-purchase/refund, identity xuyên brand và embedded file bị chặn"),
    "Emp Revenue, LuongDV, FaceID.tflx": ("Vận hành/Nhân sự/Doanh thu", "Booking conversion, FaceID, lương dịch vụ, cash allocation và renewal", "rewrite", "Tách operations, revenue-allocation và renewal mart/metric", "Allocation/renewal rule ẩn, rủi ro many-to-many/double-count và embedded file bị chặn"),
    "fast_dmku_loan flow.tfl": ("Tài chính/Khoản vay", "Loan extract gần như pass-through", "retire", "Publish trực tiếp governed warehouse view/dataset", "Tableau Prep bổ sung rất ít giá trị"),
    "KPI.tfl": ("Bán hàng/KPI nhân sự", "Tích hợp chỉ tiêu nhân viên/shop và KPI output", "rewrite", "Target fact có version và governed KPI semantic model", "Target ownership/effective period và employee identity cần governance"),
    "Union_stock.tfl": ("Tồn kho", "Stock xuyên brand, cost/value, sell-through và rolling sales velocity", "rewrite", "Inventory movement/position/aging mart với semantic measure", "Custom SQL, hard-coded stock filter, current-date window và output vật lý trùng"),
    "vmt_loan.tfl": ("Tài chính/Khoản vay", "Loan dimension/detail gần như pass-through", "retire", "Publish trực tiếp governed mart/view", "Tableau Prep là lớp serving trung gian không cần thiết"),
}


SOURCE_SYSTEMS = [
    {"id": "SRC-001", "name": "Menard Oracle ERP/POS", "domains": "bán hàng, tồn kho, khách hàng, sản phẩm, tài chính, voucher, service card, tổ chức", "observed_interface": "Oracle retail view/table", "current_pattern": "Extract trộn full/cửa sổ ngày mỗi 15 phút", "authority_status": "suy_luận", "sensitivity": "cao", "critical_gaps": "Định nghĩa view; key; delete; volume/change rate; owner; SLA"},
    {"id": "SRC-002", "name": "Chando Odoo/ECS/POS", "domains": "khách hàng, sản phẩm, bán hàng, hoàn trả, mua hàng, tồn kho", "observed_interface": "Bảng kiểu PostgreSQL/Odoo", "current_pattern": "SQL extract full và rolling-window", "authority_status": "suy_luận", "sensitivity": "cao", "critical_gaps": "Biến thể source; key; delete semantics; phạm vi company; SLA"},
    {"id": "SRC-003", "name": "Booking service", "domains": "booking, vận hành", "observed_interface": "PostgreSQL public.bookings có nested JSON field", "current_pattern": "Mỗi 15 phút lấy dòng tạo hôm nay và chưa cancel", "authority_status": "suy_luận", "sensitivity": "cao", "critical_gaps": "Update/cancel cũ; state machine; event timestamp; owner; retention"},
    {"id": "SRC-004", "name": "Pancake/PagesFM", "domains": "lead, CRM, social contact, marketing", "observed_interface": "HTTP API và PostgreSQL staging contact/message", "current_pattern": "Hằng ngày lấy page đầu rồi upsert local", "authority_status": "suy_luận", "sensitivity": "cao", "critical_gaps": "Luân chuyển credential; cursor completeness; rate limit; taxonomy; consent; key lead-booking"},
    {"id": "SRC-005", "name": "Vita/Loyalty", "domains": "loyalty, khách hàng, tổ chức, service card", "observed_interface": "API/database và feed hai chiều", "current_pattern": "Reverse ETL full/positional và dynamic target", "authority_status": "chưa_biết", "sensitivity": "cao", "critical_gaps": "System of record; contract; conflict resolution; idempotency; consumer SLA"},
    {"id": "SRC-006", "name": "HR Odoo", "domains": "nhân viên, hợp đồng, điều chuyển, tổ chức", "observed_interface": "Bảng PostgreSQL/Odoo", "current_pattern": "Full refresh mỗi bốn giờ", "authority_status": "suy_luận", "sensitivity": "nghiêm_trọng", "critical_gaps": "Employee crosswalk; SCD; nghỉ việc/delete; access/retention"},
    {"id": "SRC-007", "name": "FaceID/Attendance API", "domains": "check-in, chấm công, kiểm soát nội bộ", "observed_interface": "HTTP API", "current_pattern": "Lookback nhiều ngày hoặc destructive refresh hằng ngày", "authority_status": "suy_luận", "sensitivity": "nghiêm_trọng", "critical_gaps": "Biometric/privacy scope; identity match; timeout/retry; deletion; consent"},
    {"id": "SRC-008", "name": "FAST/Loan/Accounting", "domains": "khoản vay, đại lý, tài chính", "observed_interface": "Bảng database được discover động", "current_pattern": "Nạp hằng ngày", "authority_status": "chưa_biết", "sensitivity": "cao", "critical_gaps": "Source catalog; financial control total; key; close/reopen; owner"},
    {"id": "SRC-009", "name": "FTP/Excel/input thủ công", "domains": "E-code, chỉ tiêu, định biên, hierarchy", "observed_interface": "File FTP và Excel", "current_pattern": "Chọn latest file rồi truncate/reload", "authority_status": "chưa_biết", "sensitivity": "trung_bình-cao", "critical_gaps": "Approval/version/effective date; manifest; schema; retention; owner"},
    {"id": "SRC-010", "name": "PostgreSQL staging/DWH", "domains": "xuyên domain", "observed_interface": "83 staging DDL cùng bảng DWH/intermediate", "current_pattern": "Trộn landing, transform, history, serving và reverse ETL", "authority_status": "đã_quan_sát", "sensitivity": "cao", "critical_gaps": "Layer contract; key; retention; ownership; access; restore"},
    {"id": "SRC-011", "name": "Tableau Prep", "domains": "analytics xuyên domain", "observed_interface": "7 flow package và extract được publish", "current_pattern": "Join/calculation/aggregate/publish phía BI", "authority_status": "đã_quan_sát", "sensitivity": "cao", "critical_gaps": "Metric owner; consumer; schedule; UAT/control total; governance embedded file"},
    {"id": "SRC-012", "name": "N8N/Discord/consumer vận hành", "domains": "tự động hóa và cảnh báo", "observed_interface": "Bảng/webhook", "current_pattern": "Summary/reverse feed trực tiếp", "authority_status": "chưa_biết", "sensitivity": "cao", "critical_gaps": "Consumer contract; idempotency; delivery status; retry/DLQ; access"},
]


MAPPING_GAPS = [
    ("MAP-001", "Nghiêm trọng", "Định nghĩa Oracle view của Menard", "Monolith chỉ cho biết tên/output của Oracle retail view; thiếu join OLTP bên dưới", "Không thể xác nhận lineage OLTP table→staging", "Source DBA / Data Architect"),
    ("MAP-002", "Nghiêm trọng", "Target DAG động/chưa phân giải", "Một số DAG dựng tên target từ config hoặc giá trị runtime", "DDL, ownership và consumer lineage chưa đầy đủ", "Data Engineering"),
    ("MAP-003", "Nghiêm trọng", "Change capture của booking", "Query hiện tại lấy dòng tạo hôm nay và loại cancelled row", "Có thể bỏ sót update/cancel của booking cũ", "Vận hành / Source Owner"),
    ("MAP-004", "Nghiêm trọng", "Enterprise identity của khách hàng", "Phone/mobile/source code được dùng không nhất quán giữa brand, FaceID, Pancake và ERP", "Rủi ro false merge/split, attribution và PII", "Customer Steward"),
    ("MAP-005", "Cao", "Độ đầy đủ Pancake API", "Implementation active chỉ lấy page một; cursor code bị comment", "Tập lead/contact có thể không đầy đủ", "Marketing / API Owner"),
    ("MAP-006", "Nghiêm trọng", "Phân bổ doanh thu cash-in", "Domain nêu revenue theo cash-in; Tableau có formula phân bổ và division rule chưa giải thích", "Có thể sai revenue, payroll và margin", "Tài chính / HR Compensation"),
    ("MAP-007", "Nghiêm trọng", "Liên kết refund với sale gốc", "Return có thể xảy ra sau order gốc và làm sai first purchase đơn giản", "Customer lifecycle, revenue và retention có thể sai", "Tài chính / Bán hàng"),
    ("MAP-008", "Cao", "Attribution booking→sale", "Tableau dùng date window, rank và source-code heuristic", "Online conversion và credit nhân viên/shop có thể double count", "Vận hành / Marketing"),
    ("MAP-009", "Cao", "Vòng đời service card", "Extract hiện tại nhấn mạnh remaining quantity/current status", "Thiếu đầy đủ history issue, entitlement, consume, transfer, lock, expiry và recovery", "Loyalty / Vận hành"),
    ("MAP-010", "Cao", "Underlying item của voucher/E-code", "E-code mapping thủ công tách rời partner voucher settlement rule", "Inventory, liability và indirect revenue chưa truy vết nhất quán", "Sản phẩm / Tài chính"),
    ("MAP-011", "Cao", "Internal cross-brand và consignment", "Exclusion/ownership rule có tài liệu nhưng chưa governance end-to-end", "Có thể ghi cao consolidated external revenue và inventory ownership", "Tài chính / Chuỗi cung ứng"),
    ("MAP-012", "Cao", "Inventory movement so với position", "Hiện có stock daily/full/before-join/pivot/aging asset", "Snapshot/additivity và reconciliation semantics mơ hồ", "Inventory Steward"),
    ("MAP-013", "Cao", "Identity và lịch sử nhân viên", "Odoo/ERP left join theo employee code; bảng downstream bị destructive replace", "Có thể mất transfer/contract và historical accountability", "HR Steward"),
    ("MAP-014", "Cao", "Authority của manual master data", "Excel/FTP điều khiển E-code, target, định biên và hierarchy", "Thiếu approval/version/effective-date contract", "Business Owner / Governance"),
    ("MAP-015", "Cao", "Consumer và control của Tableau output", "Biết tên published extract nhưng chưa có ownership của dashboard/user/action", "Không thể xác nhận KPI adoption, SLA hoặc retirement", "BI Owner"),
    ("MAP-016", "Cao", "Embedded file Tableau bị chặn", "Hai flow lớn có spreadsheet nhúng và cố ý không mở", "Provenance của một số rule còn unknown", "Business Owner / Governance"),
    ("MAP-017", "Cao", "Authoritative key/type trong DDL", "79/83 DDL thiếu explicit constraint được parse; generic type phổ biến", "Không thể cưỡng chế uniqueness, FK, schema evolution và contract test", "Source DBA / Data Architect"),
    ("MAP-018", "Trung bình", "Schema drift tại staging", "Năm staging profile khác DDL được cung cấp", "Runtime schema và deployment DDL không nhất quán", "Data Engineering"),
    ("MAP-019", "Nghiêm trọng", "Đường cơ sở NFR", "Chưa có volume, change rate, freshness, concurrency, availability và RPO/RTO production", "Không thể chấm technology/scale decision đáng tin cậy", "Chủ dự án / Architect"),
    ("MAP-020", "Cao", "Authority về currency/timezone/date", "Code trộn source timestamp, UTC+7 thủ công, CURRENT_DATE và business date", "Cửa sổ không tái lập và rủi ro reconciliation xuyên domain", "Tài chính / Data Architect"),
    ("MAP-021", "Cao", "Data quality/control total", "Chưa có reconciliation catalog được duyệt xuyên source, staging, Tableau và finance/operations", "Không thể kiểm chứng an toàn legacy output", "Data Governance / Owner"),
    ("MAP-022", "Cao", "Nguồn Ads và operating cost", "Mục tiêu marketing cần Ads/Pancake/ERP COGS và operating cost nhưng chưa được cung cấp", "Không thể publish ROI/net margin analytics", "Marketing / Tài chính"),
    ("MAP-023", "Nghiêm trọng", "Ownership secret và access", "Credential/fallback được nhúng hoặc phụ thuộc file trong DAG", "Rủi ro unauthorized access và credential leakage", "Security / DataOps"),
    ("MAP-024", "Cao", "Retention, backup và disaster recovery", "Có backup table nhưng thiếu bằng chứng backup/restore cấp platform", "Recovery capability chưa biết", "DataOps"),
    ("MAP-025", "Cao", "Event contract cho reverse ETL", "Feed Vita/Booking/N8N dùng truncate/rebuild, positional insert hoặc dynamic target", "Replay và duplicate side effect mơ hồ", "Integration Owner"),
]


RISKS = [
    ("R-001", "Nghiêm trọng", "Credential bị lộ trong source DAG/config fallback", "Cao", "Nghiêm trọng", "Thu hồi/luân chuyển; quét secret; dùng managed secret/connection; audit access", "Security/DataOps"),
    ("R-002", "Nghiêm trọng", "Dữ liệu thật customer/employee/biometric/finance thiếu classification/access/retention rõ", "Cao", "Nghiêm trọng", "Classify CDE/PII; least privilege; masking; audit; purpose/retention policy", "Governance/Security"),
    ("R-003", "Kiến trúc", "Menard monolith tạo blast radius xuyên domain", "Cao", "Cao", "Tách theo source contract/data product; SLA/retry/backfill độc lập", "Data Engineering"),
    ("R-004", "Tính đúng", "Wall-clock/CURRENT_DATE làm rerun/backfill không deterministic", "Cao", "Cao", "Dùng Airflow data interval/as-of parameter; khóa timezone/date semantics", "Data Engineering"),
    ("R-005", "Độ tin cậy", "Delete/truncate trước validated load có thể để lộ bảng rỗng/dang dở", "Cao", "Cao", "Stage-and-swap/transaction; control total; atomic publication", "Data Engineering"),
    ("R-006", "Khả năng mở rộng", "Quét full-history, 10 năm và OFFSET lặp lại", "Cao", "Cao", "Incremental/CDC/keyset pagination; đo volume và tác động source", "Data Engineering/DBA"),
    ("R-007", "Tính đúng", "Thiếu source-view definition và key", "Cao", "Nghiêm trọng", "Thu thập DDL/view SQL; source contract; ghi rõ mapping confidence", "Data Architect/Source Owner"),
    ("R-008", "Mô hình dữ liệu", "Staging trộn raw, standardized, history, mart và serving", "Cao", "Cao", "Định nghĩa layer contract, retention, replay và publication boundary", "Data Architect"),
    ("R-009", "Governance", "79/83 DDL thiếu explicit constraint", "Cao", "Cao", "Khai báo key/relationship trong contract và cưỡng chế test/constraint khi an toàn", "Data Architect/DBA"),
    ("R-010", "Analytics", "Business rule phân tán giữa DAG, Tableau và Excel", "Cao", "Cao", "Rule catalog; owner/version; chuyển vào dbt/semantic layer; parity test", "Analytics Engineering/BA"),
    ("R-011", "Khách hàng", "Identity dựa trên phone có thể false-merge/false-split", "Cao", "Nghiêm trọng", "Source crosswalk, survivorship, consent, collision/manual review", "Customer Steward"),
    ("R-012", "Tài chính", "Refund/cash-in/cost/internal-sale semantics có thể làm sai revenue và margin", "Cao", "Nghiêm trọng", "Signed event fact; allocation bridge; control total; finance approval", "Finance Owner"),
    ("R-013", "Vận hành", "Booking query bỏ sót update/cancel cũ", "Cao", "Cao", "Updated-at watermark hoặc CDC; state-event fact; reconciliation", "Operations/DE"),
    ("R-014", "Tích hợp", "Reverse ETL thiếu idempotent contract có version", "Cao", "Cao", "Event/data-product contract, event ID, delivery status, replay/DLQ", "Integration Owner"),
    ("R-015", "API", "Pancake chỉ lấy page đầu có thể bỏ contact âm thầm", "Cao", "Cao", "Cursor checkpoint, completeness metric, mock/integration test", "Marketing/DE"),
    ("R-016", "Nhân sự", "Employee sync drop/recreate downstream và duplicate function che code path", "Trung bình", "Cao", "Tách ingestion/conformance/publication; SCD; contract và cleanup code", "HR/DE"),
    ("R-017", "Tồn kho", "Workaround daily/full/pivot tạo double-count và stale-position risk", "Cao", "Cao", "Movement fact + current position + periodic snapshot có căn cứ", "Inventory Owner/AE"),
    ("R-018", "BI", "Tableau published extract tạo transformation/semantic layer chưa governance", "Cao", "Cao", "Node migration register; governed mart/metric; dual-run synthetic reconciliation", "BI/AE"),
    ("R-019", "Vận hành", "Monitoring chủ yếu là log/webhook, thiếu SLO, lineage impact và runbook", "Cao", "Cao", "Observability platform/pipeline/data, ownership, dedup và runbook", "DataOps"),
    ("R-020", "Khôi phục", "Backup table không phải chiến lược backup/DR", "Trung bình", "Nghiêm trọng", "Định nghĩa backup scope, immutable copy, restore test, RPO/RTO và recovery order", "DataOps"),
    ("R-021", "Phạm vi/Chi phí", "Full stack Kafka/Spark/Iceberg/Cube/OpenMetadata/GX có thể vượt năng lực vận hành solo", "Cao", "Cao", "Phân phase capability; ADR/POC; optional profile; operational toil budget", "Architect/Owner"),
    ("R-022", "Bằng chứng", "Top-100 extract/relationship overlap có thể bị nhầm là production statistic/FK", "Trung bình", "Cao", "Gắn nhãn giả thuyết; authoritative validation an toàn privacy; không extrapolate", "Data Architect"),
]


def build_dag_rows(catalog: dict[str, str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for file in sorted(catalog):
        block = catalog[file]
        if file not in DAG_ASSESSMENT:
            raise ValueError(f"Missing manual DAG assessment: {file}")
        domain, responsibility, load_pattern, disposition, target_pattern, rationale = DAG_ASSESSMENT[file]
        rows.append({
            "artifact_path": f"VDP_Base/dags/{file}",
            "sha256": meta(block, r"SHA-256: `([^`]+)`"),
            "dag_ids": meta(block, r"DAG IDs: (.+)$"),
            "schedule": meta(block, r"Schedules: (.+)$"),
            "domain": domain,
            "current_responsibility": responsibility,
            "sources_observed": meta(block, r"Sources: (.+)$", "<none/dynamic>"),
            "targets_observed": meta(block, r"Targets: (.+)$", "<none/dynamic>"),
            "current_load_pattern": load_pattern,
            "static_findings": "; ".join(findings(block)) or "No catalog pattern finding; manual review still required",
            "target_state_disposition": disposition,
            "target_state_pattern": target_pattern,
            "assessment_rationale": rationale,
            "confidence": "observed+inferred",
            "drift_status": "MATCH baseline",
            "evidence": f"references/catalog-dags.md##{file}; current source deep-read where critical",
        })
    return rows


def ddl_domain(file: str) -> str:
    name = file.lower()
    for token, domain in [
        ("hrm_", "Nhân sự"), ("employee", "Nhân sự"), ("shift", "Nhân sự"),
        ("loan", "Tài chính/Khoản vay"), ("ku_", "Tài chính/Khoản vay"), ("agency", "Tài chính/Khoản vay"),
        ("stock", "Tồn kho"), ("purchase", "Mua hàng"),
        ("partner", "Khách hàng"), ("customer", "Khách hàng"), ("pancake", "CRM/Marketing"),
        ("booking", "Vận hành/Booking"), ("face", "Vận hành/FaceID"),
        ("card", "Service card/Loyalty"), ("voucher", "Voucher"), ("ecode", "Sản phẩm/Voucher"),
        ("item", "Sản phẩm"), ("product", "Sản phẩm"),
        ("sale", "Bán hàng"), ("revenue", "Bán hàng/Tài chính"), ("cash", "Tài chính"), ("tonghop", "Tài chính"),
        ("vita", "Vita/Reverse ETL"), ("dinhbien", "Nhân sự/Kế hoạch"), ("muctieu", "Kế hoạch/KPI"),
        ("target", "Kế hoạch/KPI"), ("caykinhdoanh", "Tổ chức"),
    ]:
        if token in name:
            return domain
    return "Xuyên domain/Chưa biết"


def ddl_disposition(file: str, table: str) -> tuple[str, str, str]:
    name = file.lower()
    if "backup" in name:
        return "retire", "Bằng chứng replay/reconciliation, không phải mutable backup table", "Workaround dạng backup"
    if "tmp" in name or "before_join" in name:
        return "retire", "Transient dbt intermediate/temp relation", "Workaround intermediate vật lý"
    if "pivot" in name:
        return "retire", "Semantic view/presentation", "Workaround serving bằng pivot vật lý"
    if "7days" in name:
        return "merge", "Một incremental event fact với rolling view có tham số", "Bảng rolling-window bị trùng"
    if "daily" in name:
        if "stock" in name:
            return "replace", "Inventory movement/current state; chỉ tạo periodic snapshot khi quyết định point-in-time yêu cầu", "Daily persistence cần business justification"
        return "replace", "Incremental event fact hoặc bounded transient model", "Daily table đang mã hóa load workaround"
    if "full" in name:
        return "replace", "Incremental immutable/current-state model theo grain", "Bảng full-history vật lý bị coupling với destructive reload"
    if name.startswith("raw_"):
        return "rewrite", "Immutable/source-standardized layer có contract và retention", "Giữ khái niệm raw nhưng phải redesign DDL/key/metadata"
    if name.startswith("excel_") or name.startswith("dwh_") or name.startswith("stg_"):
        return "replace", "Source input có governance và transformation đúng layer", "Layer nằm trong tên bảng nhưng trách nhiệm đang trộn"
    if name.startswith("vita_") or name.startswith("n8n_") or "for_vita" in name:
        return "rewrite", "Data product/reverse-ETL contract có version và governance", "Operational serving contract đang ngầm định"
    return "rewrite", "Standardized/fact/dimension model có key và type rõ", "DDL theo source shape thiếu enterprise contract"


def build_ddl_rows(catalog: dict[str, str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for file in sorted(catalog):
        block = catalog[file]
        table = meta(block, r"Table: `([^`]+)`", "<unknown>")
        counts = re.search(r"Columns: (\d+); indexes: (\d+); grants: (\d+)", block)
        column_count, index_count, grant_count = counts.groups() if counts else ("", "", "")
        issues = findings(block)
        disposition, target_pattern, rationale = ddl_disposition(file, table)
        rows.append({
            "artifact_path": f"VDP_Base/ddl/{file}",
            "sha256": meta(block, r"SHA-256: `([^`]+)`"),
            "table": table,
            "domain": ddl_domain(file),
            "column_count": column_count,
            "index_count": index_count,
            "grant_count": grant_count,
            "explicit_constraint_observed": "no" if "No explicit primary/table constraint parsed" in issues else "yes/parser-observed",
            "privacy_columns_flag": "yes" if "Contains columns requiring privacy classification" in issues else "no/static-pattern",
            "generic_type_flag": "yes" if any("Generic/wide source typing" in item for item in issues) else "no/static-pattern",
            "current_findings": "; ".join(issues) or "No catalog pattern finding; constraints and semantics still require authority validation",
            "target_state_disposition": disposition,
            "target_state_pattern": target_pattern,
            "assessment_rationale": rationale,
            "confidence": "observed+recommended",
            "drift_status": "MATCH baseline",
            "evidence": f"references/catalog-ddl.md##{file}; staging structural profile when matched",
        })
    return rows


def build_tableau_rows(catalog: dict[str, str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for file in sorted(catalog):
        block = catalog[file]
        if file not in TABLEAU_ASSESSMENT:
            raise ValueError(f"Missing manual Tableau assessment: {file}")
        domain, responsibility, disposition, target_pattern, rationale = TABLEAU_ASSESSMENT[file]
        counts = meta(block, r"Node counts: `([^`]+)`", "{}")
        parsed_counts = json.loads(counts)
        input_count = len(re.findall(r"(?m)^- `.+?` .*?relation", meta_section(block, "Inputs", "Outputs")))
        output_count = len(re.findall(r"(?m)^- `.+?` .*?datasource", meta_section(block, "Outputs", "Full node graph")))
        rows.append({
            "artifact_path": f"VDP_Base/tableau-flow/{file}",
            "sha256": meta(block, r"SHA-256: `([^`]+)`"),
            "domain": domain,
            "current_responsibility": responsibility,
            "node_count": sum(parsed_counts.values()),
            "input_count": input_count,
            "output_count": output_count,
            "logic_node_count": parsed_counts.get("transform", 0) + parsed_counts.get("superNode", 0),
            "embedded_data_status": meta(block, r"Blocked embedded files: (.+)$", "<none>"),
            "catalog_findings": meta(block, r"Findings: (.+)$", "<none>"),
            "target_state_disposition": disposition,
            "target_state_pattern": target_pattern,
            "assessment_rationale": rationale,
            "confidence": "observed+recommended",
            "drift_status": "MATCH baseline",
            "evidence": f"references/catalog-tableau.md##{file}; flow metadata only",
        })
    return rows


def meta_section(block: str, start: str, end: str) -> str:
    match = re.search(rf"(?s)### {re.escape(start)}\s+(.*?)(?:### {re.escape(end)}|$)", block)
    return match.group(1) if match else ""


def write_source_systems(path: Path) -> None:
    key_map = {
        "name": "ten", "domains": "cac_domain", "observed_interface": "giao_dien_da_quan_sat",
        "current_pattern": "pattern_hien_tai", "authority_status": "trang_thai_authority",
        "sensitivity": "do_nhay_cam", "critical_gaps": "khoang_trong_trong_yeu",
    }
    lines = ["phien_ban: '0.1'", "trang_thai: de_xuat_hien_trang", "cac_he_thong:"]
    for row in SOURCE_SYSTEMS:
        lines.append(f"  - id: {row['id']}")
        for key in ["name", "domains", "observed_interface", "current_pattern", "authority_status", "sensitivity", "critical_gaps"]:
            value = str(row[key]).replace("'", "''")
            lines.append(f"    {key_map[key]}: '{value}'")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("workspace", type=Path)
    args = parser.parse_args()
    workspace = args.workspace.resolve()
    refs = workspace / "skills" / "vdp-enterprise-data-platform" / "references"
    output = workspace / "vdp-data-pipeline" / "docs" / "01-current-state"
    output.mkdir(parents=True, exist_ok=True)

    dag_catalog = sections(refs / "catalog-dags.md", ".py")
    ddl_catalog = sections(refs / "catalog-ddl.md", ".sql")
    tableau_catalog = {k: v for k, v in sections(refs / "catalog-tableau.md", ".tfl").items()}
    tableau_catalog.update(sections(refs / "catalog-tableau.md", ".tflx"))

    dag_rows = build_dag_rows(dag_catalog)
    ddl_rows = build_ddl_rows(ddl_catalog)
    tableau_rows = build_tableau_rows(tableau_catalog)

    write_csv_vi(output / "dag-disposition.csv", list(dag_rows[0]), dag_rows)
    write_csv_vi(output / "load-semantics-matrix.csv", [
        "artifact_path", "sha256", "dag_ids", "schedule", "domain", "sources_observed", "targets_observed",
        "current_load_pattern", "static_findings", "confidence", "drift_status", "evidence",
    ], dag_rows)
    write_csv_vi(output / "ddl-table-disposition.csv", list(ddl_rows[0]), ddl_rows)
    write_csv_vi(output / "tableau-rule-migration-register.csv", list(tableau_rows[0]), tableau_rows)
    write_csv_vi(output / "mapping-gap-register.csv", ["gap_id", "severity", "subject", "observed_gap", "impact", "proposed_owner", "status"], [
        {"gap_id": i, "severity": s, "subject": sub, "observed_gap": gap, "impact": impact, "proposed_owner": owner, "status": "open"}
        for i, s, sub, gap, impact, owner in MAPPING_GAPS
    ])
    write_csv_vi(output / "risk-register.csv", ["risk_id", "category", "risk", "probability", "impact", "mitigation", "proposed_owner", "status"], [
        {"risk_id": i, "category": c, "risk": risk, "probability": p, "impact": impact, "mitigation": mitigation, "proposed_owner": owner, "status": "open"}
        for i, c, risk, p, impact, mitigation, owner in RISKS
    ])
    write_source_systems(output / "source-system-register.yaml")

    summary = {
        "trang_thai": "thanh_cong",
        "nguon": "chỉ dùng catalog của skill đã được làm sạch",
        "dag_rows": len(dag_rows),
        "ddl_rows": len(ddl_rows),
        "tableau_rows": len(tableau_rows),
        "source_systems": len(SOURCE_SYSTEMS),
        "mapping_gaps": len(MAPPING_GAPS),
        "risks": len(RISKS),
        "output": str(output),
    }
    # ensure_ascii tránh lỗi code page cp1258 của PowerShell cũ trên Windows.
    print(json.dumps(summary, ensure_ascii=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
