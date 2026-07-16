# Dependency và đường găng

## 1. Dependency graph

```mermaid
flowchart LR
    G9["G9: Phê duyệt execution baseline"] --> R0["R0: Repo/CI/Core/Evidence"]
    R0 --> C0["Booking contract và owner rules"]
    C0 --> R1["R1: Synthetic Booking Source"]
    R0 --> POC["Lakehouse compatibility POC"]
    R1 --> R2["R2: CDC Bronze/Silver skeleton"]
    POC --> R2
    R2 --> M3["Booking facts/marts"]
    C0 --> M3
    M3 --> S3["Booking semantic metrics"]
    S3 --> B3["Booking decision dashboard"]
    B3 --> U3["R3: Booking UAT/release"]
    C0 --> IDP["Identity policy"]
    R2 --> IDP
    IDP --> R4["R4: Identity/conformed core"]
    R4 --> R5["R5: Customer/Loyalty"]
    R4 --> F0["Finance/Inventory authority"]
    F0 --> R6["R6: Finance/Inventory"]
    R5 --> R7["R7: Marketing attribution"]
    R6 --> R7
    API["Ads/Pancake contracts"] --> R7
    R3 --> R8["R8: Executive/AI-ready"]
    R5 --> R8
    R6 --> R8
    R7 --> R8
    R0 --> X["Governance/DQ/Observability/Security/DR/Capacity"]
    X --> R3
    X --> R4
    X --> R5
    X --> R6
    X --> R7
    X --> R8
    R3 --> R9["R9: Final hardening/release"]
    R8 --> R9
    X --> R9
```

## 2. Critical path

`G9 → execution controls/repo → Booking owner contract → synthetic source → interoperability POC + CDC → Bronze/Silver → Booking facts → metric approval → decision dashboard → UAT → release hardening`

Đây là critical path của MVP. Customer/Finance/Marketing không được đưa vào đường găng MVP; nếu owner blocker kéo dài, platform vẫn phải chứng minh được Booking slice mà không tự tạo rule giả.

## 3. Có thể song song

| Stream A | Stream B | Điều kiện |
|---|---|---|
| Compose core | CI/security foundation | Folder/config contract đã ổn định |
| Generator base | Lakehouse POC | Source schema version không đổi phá vỡ |
| Booking owner workshop | Infrastructure POC | Không code semantic bị block |
| Dashboard wireframe | Mart implementation | KPI questions/grain đã được duyệt; formula vẫn ở semantic contract |
| Identity discovery | Booking build | WIP build vẫn 1; discovery tối đa 1 |
| Finance/Inventory workshops | Customer build | Không sử dụng kết quả chưa duyệt trong code |
| Governance metadata | Mỗi model/contract | Controls phát triển cùng product |
| Observability instrumentation | Mỗi runtime component | SLI được định nghĩa trước promotion |

## 4. Không được song song sai dependency

- Connector trước source contract/change semantics.
- Current booking state trước state machine.
- Customer 360 trước identity policy.
- Employee performance trước allocation rule.
- Cash-in trước payment status authority; net margin trước cost scope.
- Inventory balance trước opening checkpoint/movement sign/UOM.
- Loyalty tier/ROI trước tier/expiry/cost policy.
- Attribution trước campaign mapping, touchpoint window và margin basis.
- Dashboard certified trước metric reconciliation/RLS.
- Executive view trước domain metrics certified.
- Release trước restore/security/regression evidence.

## 5. Dependency types

- `HARD_TECHNICAL`: downstream không chạy được; gate tự động chặn.
- `HARD_SEMANTIC`: code có thể chạy nhưng kết quả không được publish; owner phải duyệt.
- `CONTROL`: security/DQ/lineage/SLO thiếu thì asset ở `DRAFT`.
- `CAPACITY`: dependency tài nguyên/WIP; không giải bằng cách mở thêm work package.
- `OPTIONAL`: Power BI/Cube/Spark/OpenMetadata/Loki chỉ kích hoạt theo trigger.

## 6. Blocker aging

Owner blocker được review hằng tuần. Sau 2 tuần không quyết định: thu hẹp scope/giữ metric draft. Sau 4 tuần: reforecast release và kích hoạt contingency. Không tự chọn giá trị “hợp lý” để giữ lịch.
