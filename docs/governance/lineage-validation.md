# Tiêu chuẩn Validation Lineage

## 1. Mục tiêu

Lineage phải trả lời: dữ liệu đến từ đâu, được biến đổi thế nào, ai dùng, change/incident ảnh hưởng đâu và mức tin cậy của từng edge.

## 2. Validation checks

| ID | Check | Severity |
|---|---|---|
| LIN-001 | Published asset có upstream/downstream owner-known | Critical |
| LIN-002 | dbt `ref/source` edges khớp manifest | Critical |
| LIN-003 | Airflow/OpenLineage input/output khớp declared contract | High |
| LIN-004 | CDE column lineage tới source/metric không đứt | Critical |
| LIN-005 | Semantic metric có mart/model và dashboard exposure | Critical |
| LIN-006 | Dashboard không đọc raw/staging/intermediate | Critical |
| LIN-007 | Dynamic target/source view không được đánh `confirmed` | High |
| LIN-008 | Deprecated/retired asset không còn active consumer | Critical trước retire |
| LIN-009 | Reverse delivery có source, target, idempotency/action owner | Critical |
| LIN-010 | Lineage event không chứa secret/PII payload | Critical |

## 3. Impact analysis procedure

1. Xác định field/model/contract/version thay đổi.
2. Traverse downstream dataset → metric → dashboard → action/reverse feed.
3. Xác định CDE/classification/owner/SLO.
4. Phân loại impact correctness, privacy, performance, compatibility.
5. Lấy approval của producer + impacted consumer owners.
6. Chạy synthetic consumer/parity/reconciliation tests.
7. Lưu impact report với commit/run evidence.

## 4. Runtime validation

Mỗi publish run phát dataset input/output namespace/name/version, job/run ID, event time và facets không nhạy cảm. Compare with declared lineage. Missing runtime edge có thể do instrument gap; không tự kết luận data missing. Repeated mismatch tạo governance issue.

## 5. Column lineage caveat

Parser có thể sai với dynamic SQL, macro, UDF, JSON và BI calculation. CDE column lineage cần manual assertion/STM và test đối chiếu. Confidence hiển thị rõ; không tạo sơ đồ đẹp nhưng sai.

## 6. Acceptance evidence

Booking MVP phải trace được: synthetic source booking change → raw offset → staging record → booking event/accumulating → semantic KPI → Superset/Power BI exposure → operations action owner; cancel cũ và late event vẫn trace được.

