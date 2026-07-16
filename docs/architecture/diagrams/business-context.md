# Sơ đồ bối cảnh nghiệp vụ và hệ thống

**Mã:** VDP-P2-DIA-CTX-001  
**Mục đích:** Cho thấy actor, nguồn synthetic/contracted, platform greenfield và quyết định được hỗ trợ.  
**Boundary:** Không mô tả estate cũ như source production; mọi nguồn runtime thuộc hệ thống mô phỏng mới hoặc adapter có contract.

```mermaid
flowchart LR
    subgraph Actors["Stakeholder và người ra quyết định"]
      OPS["Team vận hành"]
      FIN["Kế toán / Tài chính"]
      SAL["Sales / Marketing"]
      CS["CSKH / Loyalty"]
      INV["E-commerce / Inventory"]
      HR["HR / Quản lý hiệu suất"]
      EXE["Ban điều hành"]
      ANA["Analyst / Data Scientist tương lai"]
    end

    subgraph Sources["Nguồn của hệ thống greenfield"]
      OLTP["Synthetic MySQL OLTP"]
      API["Synthetic / contracted API adapters"]
      FILE["Synthetic file và governed manual input"]
      ADS["Ads/Pancake/ERP adapters khi có contract"]
    end

    VDP["VDP Enterprise Data Platform\nIngestion → Storage → Modeling → Semantic → Serving"]

    OLTP --> VDP
    API --> VDP
    FILE --> VDP
    ADS --> VDP

    VDP --> OPS
    VDP --> FIN
    VDP --> SAL
    VDP --> CS
    VDP --> INV
    VDP --> HR
    VDP --> EXE
    VDP --> ANA
```

## Quyết định theo stakeholder

| Stakeholder | Quyết định được hỗ trợ | Data product chính | Action đầu ra |
|---|---|---|---|
| Vận hành | Booking nào trễ/SLA risk, bottleneck ở đâu | Booking Operations | Exception queue, owner, due time |
| Kế toán | Công nợ/cash-in/margin nào cần ưu tiên | Finance & Margin | Collection/reconciliation action |
| Sales/Marketing | Campaign/channel nào tạo profit thật | Marketing Funnel | Budget reallocation proposal |
| CSKH/Loyalty | Nhóm nào cần giữ chân/chăm sóc | Customer/Loyalty | Care/reactivation queue |
| Inventory | SKU nào OOS/overstock/slow-moving | Inventory | Reorder/transfer/markdown action |
| HR/Quản lý | Allocation/target/SLA nào bất thường | Employee Performance | Coaching/workload action |
| Điều hành | Outcome nào lệch và driver nào đóng góp | Executive Metrics | Domain drill và decision owner |
| AI/ML tương lai | Dataset nào point-in-time correct | AI-ready Curated | Feature research; chưa train model |

## Giải thích boundary

Legacy artifact không nằm trong runtime diagram. Nó chỉ là evidence ngoài hệ thống, dùng trong Phase 1 để hiểu domain và không được coi là hệ thống cần cutover.

