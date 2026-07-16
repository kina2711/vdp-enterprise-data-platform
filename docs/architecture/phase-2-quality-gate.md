# Cổng chất lượng Phase 2 — Kiến trúc tổng thể

**Mã cổng:** G2  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** `ĐẠT — ĐÃ ĐƯỢC CHỦ DỰ ÁN PHÊ DUYỆT`  
**Ngày phê duyệt:** 16/07/2026  
**Điều kiện sang Phase 3:** Đã thỏa mãn. Chủ dự án đã xác nhận `CONFIRM PHASE 2`, phê duyệt logical architecture, service class/NFR đề xuất và việc giữ các NFR chưa biết làm đầu vào bắt buộc cho ADR/POC.

## 1. Kết quả quality gate

| ID | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| G2-01 | Phase 1.5 đã được phê duyệt | ĐẠT | `docs/roadmap/phase-1.5-quality-gate.md` |
| G2-02 | Kiến trúc giữ định vị greenfield và synthetic-only | ĐẠT | AP-001/AP-002, DEC-POS-001, business context |
| G2-03 | Business capability truy được tới architecture component | ĐẠT | `target-architecture.md`, traceability AR-001–AR-025 |
| G2-04 | Có Architecture Diagram tổng thể | ĐẠT | `target-architecture.md` — mô hình bốn plane |
| G2-05 | Có Data Flow Diagram | ĐẠT | `diagrams/end-to-end-data-flow.md` |
| G2-06 | Có Component Diagram | ĐẠT | `diagrams/component-architecture.md` |
| G2-07 | Có Deployment Diagram | ĐẠT | `diagrams/deployment-architecture.md` |
| G2-08 | Có Layer Diagram và layer contract | ĐẠT | `diagrams/data-layer-architecture.md` |
| G2-09 | Có business/system context | ĐẠT | `diagrams/business-context.md` |
| G2-10 | Trust boundary, classification, persona, secret và audit rõ | ĐẠT | `security-trust-boundaries.md` |
| G2-11 | Failure, retry, replay, backup, restore và recovery order rõ | ĐẠT | `failure-recovery-model.md` |
| G2-12 | Local, CI và production-reference được phân biệt | ĐẠT | Deployment diagram và claim boundary |
| G2-13 | Booking vertical slice có end-to-end flow | ĐẠT | Data-flow sequence diagram và canonical backbone |
| G2-14 | Daily/full/7days được redesign theo semantics | ĐẠT | AP-007 và data-layer decision tree |
| G2-15 | Semantic metric nằm ngoài BI và hỗ trợ Superset/Power BI parity | ĐẠT | Target/component architecture |
| G2-16 | Reverse delivery có idempotent delivery contract | ĐẠT | AP-018, target architecture và failure model |
| G2-17 | NFR có trạng thái, owner và validation; không che unknown | ĐẠT | `nfr-catalog.yaml` |
| G2-18 | Không chốt sản phẩm trước Phase 3 | ĐẠT | Technology-neutral decision points |
| G2-19 | Chủ dự án phê duyệt các quyết định D2-001–D2-008 | ĐẠT | Xác nhận `CONFIRM PHASE 2` ngày 16/07/2026 |

## 2. Các quyết định cần phê duyệt

| ID | Quyết định kiến trúc đề xuất | Tác động |
|---|---|---|
| D2-001 | Dùng logical architecture bốn plane: Data, Control, Consumption, Governance/Security/Operations | Tách rõ trách nhiệm và ownership; Phase 3 chọn product cho từng capability |
| D2-002 | Dùng ingestion kép: selective CDC cho event cần freshness/replay; batch/API/file incremental cho nguồn còn lại | Tránh CDC hóa mọi thứ và giảm stateful service/toil |
| D2-003 | Dùng layer L0 Raw → L1 Standardized → L2 Core → L3 Mart → L4 Semantic/Serving; AI-ready là curated boundary riêng | Loại bỏ mixed `staging`; daily/full/7days không còn là layer |
| D2-004 | Canonical identity, fact và metric nằm ngoài BI; Superset/Power BI chỉ tiêu thụ và presentation | Ngăn metric drift; dual BI cần parity/security test |
| D2-005 | Raw/PII/HR/finance/biometric-like zone bị restricted; BI chỉ đọc published semantic/curated dataset | Yêu cầu workload identity, RLS/CLS/masking/audit |
| D2-006 | Local Compose chỉ là development/integration; production-reference là logical deployment riêng | Không claim HA sai; Phase 7 phải có runtime/restore evidence |
| D2-007 | Chấp nhận service class đề xuất: OP-1 ≤15 phút, OP-2 ≤2 giờ, AN-1 hằng ngày; RPO/RTO theo `nfr-catalog.yaml` | Trở thành input chấm CDC/storage/query/orchestration ở Phase 3 |
| D2-008 | Chưa chọn Kafka/Spark/Iceberg/Trino/Cube/OpenMetadata/GX hoặc alternative; mọi lựa chọn phải qua ADR/POC | Giữ kiến trúc technology-neutral và tránh over-engineering |

## 3. NFR chưa biết không được che giấu

| NFR | Trạng thái | Cách xử lý nếu G2 được duyệt |
|---|---|---|
| Production user/concurrency | Chưa biết | Phase 3 dùng workload scenario và sensitivity; không claim capacity production |
| Hardware/cloud/license budget | Chưa biết | Chủ dự án cung cấp inventory/budget trước cost score cuối |
| Retention theo data class | Chưa biết | So sánh scenario 30 ngày/1 năm/7 năm; chốt ở Phase 6 |
| Volume/change rate thực tế | Không có production evidence | Dùng synthetic benchmark 1M/10M/100M; 1B là design ceiling, không phải laptop benchmark claim |
| Missing source-view authority | MAP-001–MAP-025 còn mở | Không block logical architecture; block physical mapping/metric khi dependency yêu cầu |

## 4. Rủi ro kiến trúc còn lại

| Risk | Residual impact | Mitigation/next gate |
|---|---|---|
| Logical design quá rộng so với solo capacity | Medium/High | Core profile + optional capability + toil budget trong ADR |
| Freshness/RPO/RTO đề xuất quá cao/thấp | High | Owner phê duyệt và POC đo; re-baseline nếu không có business value |
| 1B-row goal bị hiểu là benchmark đã đạt | High | Ghi rõ design ceiling; chỉ claim kết quả có report/hardware evidence |
| Dual BI tăng drift và maintenance | Medium/High | Superset baseline; Power BI optional; parity gate |
| Security control mô phỏng nhưng chưa runtime | High | Phase 6/7 implementation và negative test |
| Source semantics còn thiếu | Critical cho một số data product | Gap register/source contract trước physical implementation |

## 5. Definition of Done Phase 2

- [x] Purpose, scope, evidence, assumptions, owner, version và status rõ.
- [x] Context/data flow/component/layer/deployment diagram có giải thích.
- [x] Security/trust boundary và failure/recovery path được thiết kế.
- [x] Booking MVP, customer identity, semantic/BI, AI-ready và reverse delivery có logical boundary.
- [x] NFR catalog phân biệt confirmed/proposed/unknown.
- [x] Traceability từ Phase 1 risk/assumption tới capability và test evidence.
- [x] Technology choice được hoãn đúng sang Phase 3.
- [x] Chủ dự án phê duyệt D2-001–D2-008 và cho phép bắt đầu Phase 3.

## 6. Bản ghi quyết định

| Trường | Nội dung chủ dự án xác nhận |
|---|---|
| Quyết định | `PHÊ DUYỆT` |
| D2-001 đến D2-006 | Chấp nhận |
| D2-007 service class/NFR | Chấp nhận |
| D2-008 hoãn lựa chọn sản phẩm sang Phase 3 | Chấp nhận |
| Unknown NFR được giữ làm ADR/POC input | Có |
| Cho phép bắt đầu Phase 3 | Có |
| Bằng chứng | Chủ dự án phản hồi `CONFIRM PHASE 2` ngày 16/07/2026 |

## 7. Cách phản hồi

- `CONFIRM PHASE 2` — chấp nhận D2-001–D2-008, giữ unknown làm input ADR/POC và cho phép Phase 3.
- `CONDITIONAL CONFIRM PHASE 2: ...` — chấp nhận có điều kiện, ghi giá trị hoặc quyết định cần sửa.
- Hoặc nêu phần cần chỉnh; Phase 2 tiếp tục mở.

## 8. Điểm dừng

Điểm dừng này đã được giải phóng ngày 16/07/2026. Phase 3 được phép lập ADR và POC plan, nhưng chưa được scaffold hoặc triển khai stack trước khi G3 được phê duyệt.
