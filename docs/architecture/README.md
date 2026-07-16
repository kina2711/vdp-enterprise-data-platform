# Phase 2 — Thiết kế kiến trúc tổng thể

**Dự án:** VDP Enterprise Data Platform  
**Mã phase:** G2  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt tại G2 ngày 16/07/2026  
**Định vị:** Hệ thống greenfield độc lập, synthetic-only; không phải migration hoặc rebuild hệ thống tham chiếu

## 1. Mục tiêu

Phase 2 xác định kiến trúc logic và các boundary bắt buộc trước khi lựa chọn sản phẩm ở Phase 3. Tài liệu trả lời:

- Platform phải cung cấp capability nào cho Booking/Operations, Customer/Loyalty, Finance, Inventory, Marketing và BI?
- Data đi qua những layer nào và contract ở mỗi boundary là gì?
- Thành phần nào thuộc data plane, control plane, consumption plane và governance/operations plane?
- Dữ liệu nhạy cảm đi qua trust boundary nào?
- Failure được cô lập, replay, reconcile và recover như thế nào?
- Môi trường local, CI và production-reference khác nhau ra sao?
- NFR nào đã xác nhận, đề xuất hoặc còn chưa biết?

## 2. Bộ tài liệu

| File | Vai trò |
|---|---|
| [architecture-principles.md](architecture-principles.md) | Nguyên tắc và invariant điều khiển mọi quyết định kiến trúc |
| [target-architecture.md](target-architecture.md) | Kiến trúc đích logic tổng thể, capability, boundary và trade-off |
| [diagrams/business-context.md](diagrams/business-context.md) | System context và stakeholder/business decision flow |
| [diagrams/end-to-end-data-flow.md](diagrams/end-to-end-data-flow.md) | Luồng CDC, batch/API/file, modeling, BI, AI-ready và reverse delivery |
| [diagrams/component-architecture.md](diagrams/component-architecture.md) | Component và interface logic; không khóa vendor |
| [diagrams/data-layer-architecture.md](diagrams/data-layer-architecture.md) | Landing/raw/standardized/core/mart/semantic/serving contract |
| [diagrams/deployment-architecture.md](diagrams/deployment-architecture.md) | Local, CI và production-reference deployment boundary |
| [security-trust-boundaries.md](security-trust-boundaries.md) | Zone, classification, identity, authorization, encryption và audit |
| [failure-recovery-model.md](failure-recovery-model.md) | Failure mode, idempotency, replay, backup, RPO/RTO và recovery order |
| [nfr-catalog.yaml](nfr-catalog.yaml) | NFR có trạng thái `confirmed`, `proposed` hoặc `unknown` |
| [architecture-requirements-traceability.csv](architecture-requirements-traceability.csv) | Truy vết requirement/risk Phase 1 sang capability và bằng chứng Phase 2 |
| [phase-2-quality-gate.md](phase-2-quality-gate.md) | Cổng phê duyệt trước Phase 3 |

## 3. Quy tắc sử dụng

- Sơ đồ Phase 2 là logical design. Tên capability như “event transport”, “analytical storage” hoặc “catalog” không đồng nghĩa đã chọn Kafka, Iceberg hay OpenMetadata.
- MySQL synthetic source là assumption A-003 đã duyệt, nhưng target analytical store chưa được chọn.
- Superset là BI OSS baseline và Power BI là lựa chọn theo A-005; cả hai không được sở hữu canonical business metric.
- Mọi con số NFR chưa có evidence phải mang trạng thái `proposed` hoặc `unknown`.
- G2 đã đạt; Phase 3 được phép chấm technology option và lập ADR/POC plan.

## 4. Trình tự đọc

Đọc `architecture-principles.md` → `target-architecture.md` → năm sơ đồ → security/failure/NFR → traceability → quality gate.
