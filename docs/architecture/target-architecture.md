# Kiến trúc đích logic của VDP Enterprise Data Platform

**Mã tài liệu:** VDP-P2-ARC-001  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đề xuất — chờ phê duyệt G2  
**Loại kiến trúc:** Greenfield logical architecture  
**Không phải:** Technology ADR, product BOM hoặc production deployment claim

## 1. Mục tiêu kiến trúc

Kiến trúc phải hỗ trợ ba kết quả đồng thời:

1. **Engineering:** ingest batch/CDC/API/file đúng semantics, replay được, test được và scale theo workload.
2. **Governed analytics:** một canonical model/metric cho Booking, Customer/Loyalty, Finance, Inventory và Marketing.
3. **Decision support:** dashboard đi từ outcome → driver → exception → business object → owner/action, trên Superset và tùy chọn Power BI.

## 2. Bối cảnh và bằng chứng đầu vào

Thiết kế phản hồi trực tiếp các phát hiện Phase 1:

- 38 DAG đang trộn orchestration, extraction, business transform, mart và reverse ETL;
- 16 destructive refresh, 17 wall-clock, các full/7days/daily path cạnh tranh;
- 79/83 DDL thiếu explicit constraint được parser quan sát;
- staging đang trộn landing, standardization, integration, workspace và serving;
- business rule nằm rải ở DAG, Tableau Prep và Excel;
- Pancake pagination, booking update/cancel, identity, refund, cash-in và reverse delivery có gap;
- 54/83 DDL có chỉ báo dữ liệu cần privacy classification;
- một người vận hành 15–20 giờ/tuần nên cần optional profile và ít stateful service.

Các bằng chứng này chỉ dùng để hiểu requirement. Hệ thống đích được thiết kế và xây dựng mới, không phải migration của estate tham chiếu.

## 3. Mô hình kiến trúc bốn plane

```mermaid
flowchart TB
    subgraph BP["Business và Consumption Plane"]
      D1["Operational decision products"]
      D2["Management / Executive analytics"]
      D3["Customer, Loyalty, Finance, Inventory, Marketing"]
      D4["AI-ready curated datasets"]
    end

    subgraph DP["Data Plane"]
      SRC["Synthetic OLTP + synthetic API/file + contracted external adapters"]
      ING["CDC / incremental / batch / API ingestion"]
      RAW["Immutable landing/raw"]
      STD["Source-standardized"]
      CORE["Canonical core và conformed identity"]
      MART["Business facts, snapshots và analytical marts"]
      SEM["Governed semantic metrics"]
      SERV["BI datasets / query / exports / reverse delivery"]
      SRC --> ING --> RAW --> STD --> CORE --> MART --> SEM --> SERV
    end

    subgraph CP["Control Plane"]
      ORC["Orchestration và dependency"]
      CON["Schema/data/metric contracts"]
      RUN["Run, offset, checkpoint, manifest, delivery ledger"]
      CICD["CI/CD và artifact promotion"]
    end

    subgraph GOP["Governance, Security và Operations Plane"]
      META["Catalog, metadata và lineage"]
      DQ["Quality và reconciliation"]
      SEC["Identity, secrets, access, masking, audit"]
      OBS["Metrics, logs, freshness, SLO, alert, runbook"]
      BDR["Backup, restore và DR"]
    end

    SERV --> BP
    CP -. điều khiển .-> DP
    GOP -. kiểm soát xuyên suốt .-> DP
    GOP -. kiểm soát .-> BP
```

### 3.1 Data Plane

Data Plane xử lý và lưu dữ liệu. Nó không tự quyết định schedule, access hoặc lifecycle contract. Mỗi layer có input/output contract và publication rule riêng.

### 3.2 Control Plane

Control Plane quản lý dependency, data interval, offset/checkpoint, retry, backfill, manifest, schema compatibility, deployment và run state. Nó ngăn việc scheduler trở thành nơi chứa business transformation.

### 3.3 Consumption Plane

Consumption Plane cung cấp governed dataset/metric cho dashboard, analysis, export và feature-ready dataset. Consumer không truy cập trực tiếp raw/restricted zone.

### 3.4 Governance/Security/Operations Plane

Plane này áp dụng xuyên suốt thay vì “gắn thêm” sau implementation. Tool có thể thay đổi ở Phase 3; control objective không thay đổi.

## 4. Capability map

| Capability | Trách nhiệm | Không được làm | Bằng chứng nghiệm thu |
|---|---|---|---|
| Synthetic source simulation | Tạo entity/lifecycle/CDC/invalid scenario độc lập | Đọc/biến đổi real row | Deterministic hash, PK/FK/temporal/provenance test |
| CDC capture | Chụp insert/update/delete/order/offset cho selected events | Biến mọi pipeline thành “real time” | Snapshot/restart/delete/replay/schema test |
| Batch/API/file ingestion | Pagination/checkpoint/rate-limit/manifest/quarantine | Chỉ tải page đầu hoặc chọn latest file không manifest | Completeness, resume, duplicate và backfill test |
| Raw landing | Bảo tồn payload/envelope và ingestion metadata | Overwrite correction hoặc dùng làm BI | Immutability, retention, checksum, replay |
| Standardization | Type, rename, timezone, currency, signs, dedup, delete projection theo một nguồn | Join business xuyên nguồn | Source contract + schema/DQ/freshness test |
| Identity/conformance | Crosswalk, survivorship, collision, SCD, conformed product/shop/employee | Dùng phone làm unique enterprise key | Merge/unmerge/collision/effective-date test |
| Business facts | Event/transaction/periodic snapshot theo declared grain | Trộn date role hoặc full/daily competing truth | Grain/unique/relationship/reconciliation test |
| Analytical marts | Tối ưu một decision/domain, driver decomposition và exception | Tạo aggregate không owner/consumer | Metric/decision trace và control total |
| Semantic metrics | Canonical formula, dimensional compatibility, version, access | Để BI tự tính metric dùng chung | Superset/Power BI parity và owner approval |
| BI/decision support | Overview, diagnostic, operational queue, detail/action | KPI wall hoặc đọc raw | UAT decision-time, drill và action-owner test |
| AI-ready zone | Point-in-time feature dataset/contract, không train model | Dùng post-outcome feature hoặc claim prediction | PIT/leakage/security/dataset-card test |
| Reverse delivery | Giao output vận hành theo contract, idempotent và observable | Truncate/rebuild outbox/full history | Delivery ID/ack/retry/DLQ/replay reconciliation |
| Metadata/lineage | Asset/owner/contract/lineage/discovery | Catalog asset chưa có owner/remediation | Coverage/adoption và impact-analysis test |
| DQ/reconciliation | Schema, integrity, freshness, business control total | Chỉ kiểm tra null/unique mà bỏ business balance | Alert owner, tolerance và remediation evidence |
| Observability/SRE | SLI/SLO, lag, run, freshness, impact, alert/runbook | Coi job success là data success | Failure injection, MTTD/MTTR và restore drill |

## 5. Luồng ingestion kép

### 5.1 Event/CDC path

Áp dụng có chọn lọc cho Booking/Sale/Payment hoặc event cần replay/decoupling/freshness. Contract tối thiểu:

- source business key và operation `create/update/delete`;
- source event/change time, ingestion time, processing time;
- source sequence/offset và schema version;
- before/after hoặc payload semantics rõ;
- tombstone/delete policy;
- idempotency/dedup key;
- initial snapshot boundary;
- ordering scope;
- replay/backfill và retention;
- PII classification.

### 5.2 Batch/API/file path

Áp dụng cho Pancake/Ads, master file, plan/target và nguồn không có log capture phù hợp. Contract tối thiểu:

- data interval hoặc as-of timestamp;
- watermark/cursor/page/checkpoint;
- file manifest, checksum, schema/version/effective date;
- timeout/retry/backoff/rate limit;
- completeness/control total;
- quarantine và partial-failure policy;
- late correction/backfill;
- source owner và SLA.

Hai path hội tụ tại raw/standardized contract, không hội tụ bằng cách ép mọi nguồn thành event giả.

## 6. Canonical business backbone

Booking vertical slice dùng backbone:

```text
customer_source_identity
→ lead/contact
→ booking_event
→ checkin_event
→ service_execution
→ sale_order/sale_line
→ return/refund_event
→ payment/cash_application
→ employee_revenue_allocation
→ customer/loyalty lifecycle action
```

Mỗi bước giữ grain và timestamp riêng. Không join bằng “cùng ngày” nếu có business key/correlation key. Khi chỉ có heuristic, kết quả phải có `match_method`, `match_confidence`, `rule_version` và exception queue.

## 7. Logical data products

| Data product | Producer logic | Consumer/decision | Freshness class đề xuất | Security class |
|---|---|---|---|---|
| Booking Operations | Booking/check-in/service/sale/payment state | Team vận hành xử lý SLA/bottleneck/no-show | OP-1 ≤15 phút | Confidential, row-level |
| Customer Identity & Profile | Crosswalk/survivorship/effective attributes | Customer/Loyalty, service, marketing | OP-2 ≤2 giờ | Restricted PII |
| Customer/Loyalty | Lifecycle, cohort, RFM, tier, card, redemption | Retention/care/loyalty action | AN-1 hằng ngày | Confidential/PII masked |
| Sales & Revenue | Signed sale/return, payment/cash-in, allocation | Sales/Finance/Executive | OP-2 hoặc AN-1 theo metric | Confidential finance |
| Finance & Margin | AR, COGS, cost allocation, gross/net margin | Kế toán và budget decision | AN-1 hằng ngày/closed period | Restricted finance |
| Inventory | Movement, current position, periodic snapshot, aging | Reorder/OOS/overstock/slow move | OP-2 ≤2 giờ | Internal |
| Marketing Funnel | Ads/contact/lead/booking/order/margin attribution | Budget allocation | AN-1 hằng ngày | Confidential/PII masked |
| Employee Performance | Employee/org/shift/allocation/target | Operations/HR | AN-1 hằng ngày | Restricted HR |
| Executive Metrics | Reconciled cross-domain outcomes/drivers | Điều hành | AN-1 sau domain close | Confidential |
| AI-ready Curated | Point-in-time features và labels | Future ML research | Theo dataset version | Restricted, isolated |

Các freshness class là **đề xuất**, không phải fact production. Chủ dự án phải duyệt tại G2.

## 8. Semantic và BI boundary

Canonical metric phải được định nghĩa trước BI, gồm formula, grain, numerator/denominator, date role, timezone, currency, filters/exclusions, return/refund, dimensional compatibility, owner, version, freshness và tests.

- Superset dùng governed dataset/metric và phục vụ đường chạy OSS local.
- Power BI dùng semantic model/report có source control nếu ADR cho phép.
- DAX hoặc Superset calculated column chỉ giữ presentation-specific logic.
- Dual BI release phải pass cùng fixture, filter context, RLS và metric parity.
- Dashboard có bốn lớp: Executive → Diagnostic → Operational exception → Detail.

## 9. Reverse delivery boundary

Vita/N8N/automation-like consumer trong hệ thống greenfield được mô phỏng bằng contracted consumer adapter. Giao hàng phải có:

- `delivery_id`, business/entity key, payload schema version;
- producer run/event ID, occurred/published time;
- target, action type, idempotency key;
- delivery status, attempt, error class, ack timestamp;
- retry/backoff, DLQ và replay permission;
- consumer SLA, security scope và reconciliation.

Không truncate/rebuild outbox và không resend toàn bộ customer history cho mỗi thay đổi.

## 10. Security architecture tóm tắt

- Raw restricted zone: PII/HR/biometric/finance ở mức source, quyền tối thiểu.
- Standardized/core restricted: clear-text identifier chỉ khi business purpose cần; token/crosswalk được tách.
- Curated/semantic: mask/pseudonymize theo persona; row/column policy.
- BI: người xem chỉ truy cập dataset đã publish; không có raw credential.
- AI-ready: isolated access, purpose/retention và point-in-time contract.
- Control plane: workload identity, short-lived secret, audit mọi privileged action.

Chi tiết tại [security-trust-boundaries.md](security-trust-boundaries.md).

## 11. Deployment posture

### Local development

Một máy, nhiều optional profile; mục tiêu là reproducibility/integration, không phải HA. Chỉ bật service cần cho vertical slice. Có resource limit, health check, persistent volume và teardown.

### CI

Ephemeral environment chạy lint, unit, contract, dbt compile/test, secret/provenance scan và selected integration test. Không dùng production credential hoặc real dataset.

### Production-reference

Mô tả logical multi-zone deployment với independent stateful services, backup, encryption, network policy, workload identity, monitoring và recovery. Phase 3/7 mới chọn runtime cụ thể; không mặc định Kubernetes/cloud.

## 12. Khả năng mở rộng

Architecture scale bằng cách tách independent axis:

- tăng source partitions/connector task khi source/change rate tăng;
- tách storage/compute nếu analytical scan vượt single-node threshold;
- partition/clustering/index theo event time/business key và query evidence;
- incremental model theo changed key/partition;
- pre-aggregate/cache chỉ cho metric đã có benchmark;
- isolate interactive BI khỏi batch transform workload;
- scale stateless API/consumer độc lập;
- archive raw theo retention tier.

Spark/Iceberg/Trino chưa được chọn. Phase 3 phải chứng minh single-node/warehouse option không đáp ứng trước khi thêm distributed complexity, trừ khi learning objective được tách thành optional profile.

## 13. Maintainability và ownership boundary

| Boundary | Owner chính | Artifact |
|---|---|---|
| Source adapter/contract | Data Engineering + Source Owner | Connector/config/schema/contract/runbook |
| Standardized model | Data Engineering/Analytics Engineering | Model SQL/YAML/tests |
| Canonical identity/core fact | Data Architect + Steward + AE | Policy/model/test/exception workflow |
| Mart/metric | Analytics Engineering + Business Owner | Mart/metric catalog/reconciliation |
| Dashboard/action | BI/Analytics + Business Owner | Spec, semantic binding, UAT, action workflow |
| Platform runtime | DataOps/SRE | Environment, CI/CD, SLO, backup, runbook |
| Classification/access | Governance/Security | Policy, matrix, audit, retention |

## 14. Technology-neutral decision points chuyển sang Phase 3

| ADR cần lập | Các option tối thiểu phải so sánh | Input bắt buộc từ G2 |
|---|---|---|
| Orchestration | Airflow, Dagster, tối giản scheduler khác | Asset/task model, backfill, skills, operation cost |
| CDC/event transport | Debezium+Kafka-compatible, log capture→storage, batch incremental | Freshness, consumers, replay, change rate |
| Analytical storage | PostgreSQL/warehouse, object+open table, hybrid | Scale profile, retention, concurrency, multi-engine |
| Transform/query | SQL/dbt engine, Trino-like, Spark optional | Data size, SLA, join/shuffle benchmark |
| Catalog/DQ | dbt-native/control-first, Soda/GX, metadata platform | Owner/remediation/adoption requirement |
| Semantic/BI | dbt/SQL metrics, semantic API, Superset, Power BI, dual BI | Metric reuse, RLS, license, concurrency |
| Observability | Native+Prometheus/Grafana, centralized logs optional | SLI/SLO, incident/search/log volume |

## 15. Giới hạn và điểm chưa biết

- Production volume/change rate/concurrency chưa có evidence.
- Source authority và view definition vẫn còn gap MAP-001–MAP-025.
- Availability/RPO/RTO trong NFR catalog là đề xuất cho mô phỏng enterprise.
- Cost, license và hardware budget chưa xác nhận.
- External Ads/Pancake/ERP production access chưa nằm trong Phase 2.
- Kiến trúc không tuyên bố production HA từ local Compose.

## 16. Definition of Done kiến trúc

G2 chỉ đạt khi:

- business capability và decision product trace được tới architecture component;
- plane/layer/interface/trust boundary/failure path rõ;
- NFR có status và owner, không che unknown;
- Booking vertical slice có end-to-end logical flow;
- raw/replay, identity, metric, reverse delivery và data boundary có invariant;
- local/CI/production-reference được phân biệt;
- technology decision được chuyển đúng sang Phase 3 ADR;
- Mermaid, link, traceability và security review pass;
- chủ dự án xác nhận cổng Phase 2.

