# Gantt và lịch release mục tiêu

## Cách hiểu timeline

Ngày bắt đầu target kế thừa roadmap: 20/07/2026. Đây là planning baseline 50 tuần với capacity 15–20 giờ/tuần, không phải cam kết deadline. Owner wait và risk reserve tạo forecast 56–68 tuần; reforecast mỗi hai tuần.

```mermaid
gantt
    title VDP Execution Target — 50 tuần
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m/%Y

    section Gate và Foundation
    G9 phê duyệt execution baseline          :milestone, g9, 2026-07-20, 0d
    R0 execution control/repo/core/CI        :crit, r0, 2026-07-20, 21d
    Governance/DQ/Security nền               :x0, 2026-07-27, 329d

    section Synthetic và Walking Skeleton
    Booking owner contract                   :crit, c0, 2026-08-03, 28d
    R1 synthetic Booking source              :crit, r1, 2026-08-10, 42d
    Lakehouse interoperability POC           :crit, p1, 2026-08-31, 28d
    R2 CDC Bronze/Silver/Airflow             :crit, r2, 2026-09-21, 63d

    section Booking MVP
    Booking rule closure                     :crit, b0, 2026-09-21, 42d
    Booking facts/marts                      :crit, b1, 2026-11-09, 35d
    Semantic/dashboard                       :crit, b2, 2026-12-07, 28d
    R3 UAT/release                           :crit, milestone, r3, 2027-01-03, 0d

    section Conformed và Domains
    R4 identity/conformed core               :r4, 2026-12-07, 70d
    R5 Customer/Loyalty                      :r5, 2027-02-08, 63d
    R6 Finance/Inventory                     :r6, 2027-01-18, 126d
    Ads/Pancake contract discovery           :m0, 2027-02-22, 42d
    R7 Marketing attribution                 :r7, 2027-04-05, 63d

    section Enterprise và Release
    R8 Executive/AI-ready                    :r8, 2027-05-17, 35d
    Recovery/performance/security drills     :h1, 2027-05-31, 28d
    R9 final hardening/release               :crit, r9, 2027-06-14, 21d
    Target release                           :milestone, rel, 2027-07-04, 0d
```

## Calendar gates

| Gate | Target | Nội dung quyết định |
|---|---|---|
| R0-G | Cuối W03 | Repo/CI/core/evidence đủ để build |
| R1-G | Cuối W08 | Synthetic source deterministic/provenance |
| R2-G | Cuối W16 | CDC/lakehouse walking skeleton replayable |
| R3-G | Cuối W24 | Booking decision product proven |
| R4-G | Cuối W31 | Identity/conformed core proven |
| R5-G | Cuối W38 | Customer/Loyalty scope proven |
| R6-G | Cuối W43 | Finance/Inventory reconcile |
| R7-G | Cuối W47 | Marketing attribution scope proven |
| R8-G | Cuối W49 | Executive/AI-ready acceptance |
| R9-G | Cuối W50 | Release evidence/README/portfolio reproducible |

## Rebaseline triggers

POC critical fail; owner blocker >4 tuần; capacity <15 giờ/tuần trong 3 tuần; Sev-1; restore fail; optional component activation; scope change >10 person-days. Rebaseline phải giữ release outcome và giảm breadth trước khi giảm controls.
