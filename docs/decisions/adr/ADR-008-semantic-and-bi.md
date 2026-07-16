# ADR-008 — Semantic contract và BI coexistence

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** BI Architect / Analytics Engineering
- **Review:** Sau Booking dashboard parity POC

## Decision

Canonical dimensions, facts, KPI formula và metric version nằm trong dbt marts/semantic contract. Superset là reproducible OSS baseline. Power BI là optional client. Cube bị hoãn.

## Why

Tableau evidence cho thấy BI flow đã gánh ETL/semantic logic. VDP mới phải ngăn metric drift. Hai BI tools chỉ được thêm presentation/drill/action, không có công thức canonical riêng.

## Parity gate

Cùng synthetic fixture phải cho cùng KPI, filter semantics, timezone/currency, RLS/CLS và drill grain trong tolerance đã duyệt. Power BI Import và DirectQuery đều phải đo freshness, refresh, concurrency và license implications.

## Cube trigger

Chỉ thêm khi có ≥2 BI tools cộng API/embedded consumer, measured query concurrency/cache need hoặc semantic API reuse đủ lớn để bù model/service toil. Cube không được tạo metric truth thứ hai.

## Actionability

Dashboard phải đi từ KPI → driver → segment → record/exception → action owner; MECE/driver tree và success metric là acceptance criteria, không phải trang KPI cards.
