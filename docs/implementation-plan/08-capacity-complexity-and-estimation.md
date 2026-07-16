# Capacity, độ phức tạp và ước lượng

## 1. Capacity baseline

- Một người thực hiện chính, 15–20 giờ/tuần.
- Planning unit: 1 person-day = 6 giờ tập trung.
- Capacity danh nghĩa: 2,5–3,3 person-day/tuần.
- Capacity khả dụng cho feature build: 60%; 20% test/docs/security/evidence; 10% maintenance/upgrade; 10% risk/discovery.
- Không giả định có Business Owner toàn thời gian; thời gian chờ quyết định tách khỏi effort nhưng ảnh hưởng calendar.

## 2. Complexity rubric

| Mức | Đặc trưng | Effort thường gặp |
|---|---|---:|
| S | Một file/decision, dependency ổn định, unit test đơn giản | 1–3 ngày |
| M | Một module, 1–2 integration, rollback rõ | 3–6 ngày |
| L | Cross-module, state/schema/security hoặc owner review | 6–12 ngày |
| XL | Cross-system/stateful/end-to-end, replay/reconcile/UAT | 12–25 ngày |

Không cộng story point để tạo ngày. Effort range dựa vào unknown và được cập nhật sau spike/POC.

## 3. Forecast

| Scope | Target plan | Risk-adjusted | Điều kiện |
|---|---:|---:|---|
| R0 foundation | 3 tuần | 4–5 tuần | Component versions và local resources ổn |
| R1 synthetic source | 6 tuần chồng lấn | 7–9 tuần | Booking contract kịp W04 |
| R2 walking skeleton | W07–W16 | +3–6 tuần | Interoperability và connector state |
| R3 Booking MVP | W10–W24 | 26–34 tuần từ T0 | Owner rule + RLS/UAT không trễ |
| Full R4–R9 | 50 tuần target | 56–68 tuần | Owner/API/cost/retention/RPO decisions đúng hạn |

Target 50 tuần của roadmap không bị thay thế; `56–68` là confidence range để quản trị rủi ro, không phải lịch mới đã duyệt.

## 4. Risk reserve

- 15% technical integration reserve cho Iceberg/catalog/connectors.
- 20% semantic reserve cho Finance/Identity/Marketing/Loyalty.
- 10% upgrade/security/maintenance reserve.
- Không giấu reserve trong estimate của developer; reserve nằm ở release forecast.

## 5. Reforecast cadence

- Cuối mỗi 2 tuần: actual effort, remaining range, blocker age, test debt, WIP.
- Sau mỗi POC hoặc owner decision: cập nhật optimistic/likely/pessimistic.
- Khi forecast trượt >15%: scope/release replan, không bù bằng bỏ test/docs.
- Khi toil >20% trong 3 tuần: dừng feature, xử lý automation/stability.

## 6. Capacity scenarios

| Scenario | Strategy |
|---|---|
| 10 giờ/tuần | Chỉ R0–R3; hoãn enterprise branches; target ~40–52 tuần cho MVP |
| 15–20 giờ/tuần | Baseline tài liệu này; full scope risk-adjusted 56–68 tuần |
| 35–40 giờ/tuần | Có thể nén 28–36 tuần nhưng gate/owner wait không nén tuyến tính |
| Có thêm 1 engineer | Tách platform/CDC và analytics models sau contract; giữ một integration owner |
| Có thêm BI/BA | Wireframe/UAT/owner workshop song song; không fork metric logic |

## 7. Success measures của planning

Variance effort ở mức release <25% sau R2; blocker age hiển thị; WIP violation = 0; test/docs/security allocation không thấp hơn 20%; không có milestone “90% done” kéo dài quá hai chu kỳ.
