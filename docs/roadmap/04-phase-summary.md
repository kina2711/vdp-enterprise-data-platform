# Tóm tắt roadmap theo Phase 1–10

**Mã tài liệu:** VDP-P15-PS-001  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Sẵn sàng để chủ dự án rà soát  
**Đầu vào:** Phase 1 đã được phê duyệt ngày 16/07/2026  
**Mục đích:** Giữ cách đánh số phase đúng yêu cầu của chủ dự án, đồng thời ánh xạ sang gate, milestone và delivery wave chi tiết.

## 1. Phân biệt phase thiết kế và milestone triển khai

- **Phase 1–9** tạo và phê duyệt đường cơ sở về hiện trạng, roadmap, kiến trúc, công nghệ, repository, data model, governance, DataOps, business analysis và kế hoạch implementation.
- **Các delivery wave E1–E8** là phần thực thi code/runtime sau khi Phase 9 cho phép.
- **Phase 10** xây Business Analytics & Decision Support trên các data product đã đạt reconciliation. Discovery, KPI tree và wireframe có thể chuẩn bị sớm; dashboard production chỉ được publish sau khi upstream grain, identity, metric và quality gate đạt.
- Việc phase tài liệu đi tuần tự không có nghĩa mọi workstream phải chờ nhau. Governance, security, BA, testing, metadata và observability chạy xuyên suốt nhưng chỉ được phê duyệt chính thức tại gate tương ứng.

## 2. Bảng tổng hợp toàn bộ phase

| Phase | Mục tiêu | Deliverable trọng tâm | Điều kiện tiên quyết và dependency | Vai trò chịu trách nhiệm | Definition of Done | Rủi ro chính | Tiêu chí thành công |
|---|---|---|---|---|---|---|---|
| **1 — Đánh giá hiện trạng** | Hiểu chính xác business, source, DAG, DDL, dataset structure, Tableau logic, risk và gap | Current-state assessment; source/DAG/DDL/Tableau/load/risk/mapping registers; data-flow; quality gate | Fingerprint dự án `MATCH`; giữ real-data boundary | Principal Architect (A/R); DE, AE, BA, Governance, Security (C) | 38/38 DAG, 83/83 DDL, 7/7 Tableau flow được disposition; artifact trọng yếu đọc sâu; unknown vẫn là unknown | Static analysis bỏ sót dynamic SQL; diễn giải domain sai; rò dữ liệu thật/secret | **Đã đạt 16/07/2026**; QA pass; không có real row hoặc credential trong deliverable |
| **1.5 — Roadmap tổng quan** | Chốt scope, thứ tự, critical path, workstream song song, capacity và gate | Master roadmap; milestone backlog; deliverable register; BI strategy; phase summary; Mermaid flow/Gantt; approval gate | Phase 1 đạt; assumptions/capacity được nêu rõ | Architect (R); Project Owner (A); các lead role (C) | Mọi phase có objective, deliverable, prerequisites, dependencies, role, DoD, risk và success criteria; critical path và phần song song rõ | Roadmap quá rộng; timeline giả chính xác; technology-first; một người tự phê duyệt mọi vai trò | Chủ dự án phê duyệt hoặc phê duyệt có điều kiện; assumption có owner và closure evidence |
| **2 — Kiến trúc tổng thể** | Thiết kế business, information, data, application, technology, security và deployment view | Context/capability/data-flow/component/deployment/layer/trust-boundary diagram; NFR catalog; failure/recovery path | Phase 1.5 đạt; source authority/NFR draft | Enterprise/Data/Solution Architect (A/R); Security, DE, DataOps, BA (C) | Logical design, NFR, trust boundary, environment boundary và recovery path được review | Thiết kế theo trend; coi Docker Compose là production; thiếu NFR | Mọi capability truy được về business outcome/NFR; không component nào thiếu owner/failure model |
| **3 — Thiết kế thành phần và quyết định công nghệ** | Chọn stack tối thiểu có căn cứ và reversal condition | Decision matrix; ADR orchestration, CDC/broker, storage/table format, transform/query, DQ/catalog, observability, semantic/BI; POC plan | Phase 2 logical architecture/NFR đủ để chấm | Architect (A); DE/DataOps/AE/Governance/BI (R/C) | Mỗi ADR có alternatives, trade-off, cost/toil, security, benchmark, exit/supersede criteria | Over-engineering Kafka/Spark/Iceberg/Cube; benchmark không đại diện; lock-in | Chỉ chọn component vượt acceptance threshold; mọi optional service có trigger nâng cấp rõ |
| **4 — Cấu trúc project** | Tạo ownership boundary và engineering contract cho monorepo modular | Folder contract; config hierarchy; coding/naming/versioning; dependency lock; CI entry point; Compose profile; test taxonomy | Core ADR Phase 3 được duyệt | DataOps (R); Architect (A); DE/AE/Governance (C) | Clean checkout bootstrap được; lint/unit/schema/secret scan pass; teardown/health check có tài liệu | Repo chứa quá nhiều service; cấu hình/secret phân tán; scaffold trước ADR | Một lệnh dựng môi trường tối thiểu; CI xanh; không secret/data thật; module owner rõ |
| **5 — Data Modeling** | Định nghĩa layer, canonical entity, grain, key, time, history, reconciliation, fact/dimension/mart | Layer contract; conceptual/logical/physical model; identity policy; fact/dim specs; SCD; daily-table disposition; STM | Phase 2/3; business rules/source authority draft | Data Architect (A/R); AE (R); BA/Steward/DE (C) | Booking, sale, payment, customer, product, shop, employee, inventory grain/key/time/refund/delete/late behavior được duyệt | Phone làm enterprise key; snapshot double count; refund/cash-in/date role sai | Model test được bằng synthetic scenario; source→fact control total và as-of behavior rõ |
| **6 — Data Governance** | Chuyển governance thành control có thể kiểm thử và có owner | Ownership/stewardship; classification; data contract; DQ rule; catalog/lineage; retention; access/RBAC/masking/audit; change policy | Bắt đầu từ Phase 1; formalize sau khi model/source contract ổn định | Governance Lead (A/R); Security, Steward, DE/AE/DataOps (C/R) | Critical data element có owner, classification, contract, lineage, DQ, retention, access và remediation path | Cài tool nhưng không adoption; PII quá rộng; alert không owner | 100% asset MVP được governance; breaking change bị chặn/duyệt; DQ alert tới đúng runbook |
| **7 — DataOps** | Thiết kế environment, CI/CD, observability, secrets, backup/DR và operating model | Dev/test/prod contract; test pyramid; SLI/SLO; monitoring/logging/alerting; runbook; backup/restore/DR; capacity/cost baseline | ADR Phase 3 và structure Phase 4 | DataOps/SRE (R); Architect (A); Security/DE/AE (C) | Pipeline SLO, RPO/RTO, alert owner, restore test, release/rollback và secret control có acceptance criteria | Alert storm; backup chưa restore; laptop quá tải; “Compose = production” | Restore drill đạt mục tiêu; alert actionable; measured capacity; release có rollback evidence |
| **8 — Business Analysis** | Formalize business problem, process, rule, source authority và traceability | BRD, SRS, BPMN, use case, CRUD, glossary, business-rule catalog, data dictionary, sequence, STM, RTM | Discovery bắt đầu song song Phase 1; cần owner/evidence | BA Lead (R); Business Owner (A); Architect/Steward/DE/AE (C) | Requirement→rule→source→model→test→KPI truy vết được; exception và approval status rõ | Tài liệu mô tả happy path; code/Tableau xung đột domain doc; approval hình thức | Một vertical journey Booking truy vết end-to-end; rule trọng yếu có owner/version/test |
| **9 — Kế hoạch triển khai chi tiết** | Chuyển toàn bộ thiết kế đã duyệt thành backlog thực thi có thể nghiệm thu | Milestone/code/docs/directory register; dependency; estimate/complexity; release plan; DoR/DoD; acceptance evidence | Phase 2–8 đủ cho MVP; core ADR được duyệt | Architect/Program Lead (A/R); mọi workstream lead (R/C) | Mỗi milestone có mục tiêu, file/code/docs, prerequisites, dependency, complexity, risk, DoD, evidence và owner | Estimate giả chính xác; dependency ẩn; triển khai ngang theo công nghệ thay vì vertical slice | Critical path có capacity owner; WIP limit; MVP có release/recovery plan và measurable outcome |
| **10 — Business Analytics & Decision Support** | Tạo operational, diagnostic và decision-support product có root cause và action | Governed semantic layer; KPI/driver tree; analytical mart; dashboard wireframe/report; Superset và/hoặc Power BI; analytical study; recommendation/action workflow | Core platform/data product đã reconcile; KPI owner phê duyệt; Phase 9 cho phép execution | BI/Analytics Architect, AE (R); Business Owner (A); BA/Steward/DE (C) | Mỗi dashboard trả lời chuyện gì xảy ra, bất thường gì, nguyên nhân, đối tượng ảnh hưởng và hành động; metric parity và UAT đạt | KPI wall; double count; attribution/CLV/net margin sai; dual-BI metric drift | Booking, Customer/Loyalty, Finance/Inventory, Marketing và Executive product tạo quyết định đo được; dashboard drill tới exception/action owner |

## 3. Thứ tự thực hiện tối ưu

### 3.1 Chuỗi bắt buộc tuần tự

```text
Hiện trạng → Roadmap → Business/NFR → Kiến trúc logic → ADR công nghệ
→ Repository/contract → Synthetic source → Ingestion → Standardization
→ Identity/conformed model → Fact/mart → Semantic metric
→ Dashboard diagnostic/action → Hardening/release
```

Lý do:

1. Nếu chưa rõ grain/change semantics, CDC chỉ truyền sai dữ liệu nhanh hơn.
2. Nếu chưa có identity policy, Customer 360 và attribution sẽ false merge/split.
3. Nếu chưa chốt refund, cash-in, COGS và allocation, revenue/margin dashboard không đáng tin.
4. Nếu chưa có source contract và synthetic scenario, không thể kiểm thử replay/delete/late data an toàn.
5. Nếu chưa có governed metric, Superset và Power BI có thể cho hai con số “đúng” khác nhau.
6. Executive dashboard phải tổng hợp metric domain đã reconcile, không được tự tạo một lớp KPI riêng.

### 3.2 Công việc có thể chạy song song

| Nhánh A | Nhánh B có thể song song | Điều kiện bảo vệ |
|---|---|---|
| BA discovery và source authority | Current-state inventory/lineage | Dùng evidence status; không tự nâng inference thành fact |
| NFR discovery | Logical architecture optioning | Chưa chốt product trước khi NFR đủ |
| CI/test foundation | Synthetic-generator design | Core ADR và data boundary đã duyệt |
| Governance/classification | Data-model development | CDE owner và model grain được đồng bộ liên tục |
| Metadata/lineage automation | dbt/model implementation | Chỉ onboard asset đã có contract/owner |
| Dashboard wireframe/driver tree | Mart development | KPI formula/grain/time basis đã được phê duyệt |
| Superset presentation | Power BI presentation | Cả hai cùng đọc canonical metric và phải pass parity test |
| Marketing contract/mock | Booking/Customer implementation | Không publish ROI/net margin trước cost completeness |

### 3.3 Những việc không được chạy song song sai dependency

- Không dựng production dashboard trước metric approval.
- Không cấu hình CDC connector trước source key/change/delete semantics.
- Không xây Customer 360 trước identity/survivorship/collision policy.
- Không tính net margin trước COGS và operating-cost allocation.
- Không giữ bảng daily/full/7days chỉ để khớp tên legacy.
- Không triển khai toàn bộ optional stack trước khi POC và operating-cost gate đạt.

## 4. Đường găng

```mermaid
flowchart LR
    A["G1 đã đạt: hiện trạng và gap"] --> B["G1.5: roadmap được duyệt"]
    B --> C["BA + NFR + source authority"]
    C --> D["Kiến trúc logic và trust boundary"]
    D --> E["ADR + POC cho stack tối thiểu"]
    E --> F["Repository, CI và DataOps foundation"]
    C --> G["Grain, identity, rule và source contract"]
    F --> H["Synthetic OLTP và scenario"]
    G --> H
    H --> I["CDC / batch / API / replay"]
    I --> J["Raw và standardized data"]
    G --> K["Conformed dimension và canonical fact"]
    J --> K
    K --> L["Booking vertical slice và reconciliation"]
    L --> M["Semantic metric và operational decision dashboard"]
    M --> N["Customer/Loyalty"]
    N --> O["Finance/Inventory"]
    O --> P["Marketing attribution tới net margin"]
    P --> Q["Executive, AI-ready, security và DR release"]
    R["Governance, security, quality, lineage"] -. xuyên suốt .-> I
    R -. xuyên suốt .-> Q
```

## 5. Timeline tổng quan

Timeline là đường cơ sở cho một người làm 15–20 giờ/tuần, không phải cam kết ngày cứng. Ngày sẽ được re-baseline khi capacity hoặc scope thay đổi.

```mermaid
gantt
    title Roadmap VDP — đường cơ sở part-time 15–20 giờ/tuần
    dateFormat YYYY-MM-DD
    axisFormat %m/%Y

    section Khảo sát và quyết định
    Phase 1 hiện trạng — đã đạt                    :done, p1, 2026-07-01, 2026-07-16
    Phase 1.5 roadmap và phê duyệt                 :active, p15, 2026-07-17, 2w
    BA NFR và source authority                     :ba, 2026-07-27, 8w
    Phase 2 kiến trúc tổng thể                     :p2, 2026-08-17, 4w
    Phase 3 ADR và kế hoạch POC                    :p3, 2026-08-31, 4w

    section Nền tảng kỹ thuật và dữ liệu giả
    Phase 4 repository CI và DataOps skeleton      :p4, 2026-09-07, 5w
    Phase 5 data architecture identity             :p5, 2026-09-14, 9w
    Phase 6 governance và security                 :p6, 2026-07-20, 46w
    Phase 7 DataOps và observability               :p7, 2026-09-07, 38w
    Synthetic enterprise source                    :syn, 2026-09-14, 9w

    section Pipeline và core model
    CDC batch API và replay                        :ing, 2026-10-12, 10w
    Raw standardized và core integration           :core, 2026-11-09, 9w
    Booking operations vertical slice              :book, 2026-12-07, 12w

    section Analytics theo domain
    Customer và Loyalty                            :cust, 2027-01-25, 10w
    Finance và Inventory                           :fin, 2027-03-01, 11w
    Marketing attribution                          :mkt, 2027-04-05, 9w
    Semantic và decision dashboard                 :sem, 2027-01-18, 19w

    section Kế hoạch và phát hành
    Phase 9 baseline kế hoạch triển khai chi tiết  :p9, 2026-11-23, 2w
    AI-ready dataset                               :ai, 2027-05-03, 6w
    Security performance restore và DR             :hard, 2027-05-17, 6w
    Phase 10 Executive và portfolio release        :rel, 2027-06-07, 4w
```

## 6. Ánh xạ phase sang milestone thực thi

| Phase thiết kế | Milestone/delivery wave chịu ảnh hưởng |
|---|---|
| Phase 1 | M01; input cho toàn bộ M02–M17 |
| Phase 1.5 | Master roadmap; sequencing M00–M17; E1–E8 |
| Phase 2 | M03 logical architecture; M05–M08 deployment/data path |
| Phase 3 | M03 ADR suite; technology gate cho M04, M06, M08, M14, M15 |
| Phase 4 | M04 repository/CI foundation |
| Phase 5 | M08 raw/standardized, M09 identity, M10–M13 marts |
| Phase 6 | M14 và control xuyên M04–M17 |
| Phase 7 | M04, M06/M07 observability, M15 hardening |
| Phase 8 | M02 và traceability xuyên M09–M13 |
| Phase 9 | `01-detailed-milestones.md`, `02-deliverable-register.md`, release backlog |
| Phase 10 | M10–M13, M16–M17 và các dashboard/analytical study/action workflow |

## 7. Nguyên tắc điều chỉnh roadmap

- Mỗi thay đổi scope phải cập nhật dependency, risk, capacity và Definition of Done.
- Không coi ngày dự kiến là bằng chứng hoàn thành.
- Chỉ đưa milestone sang `Sẵn sàng` khi prerequisite có evidence.
- Chỉ đưa milestone sang `Hoàn tất` khi code, test, reconciliation, documentation và operating evidence đều đạt.
- Mọi công nghệ optional phải có trigger, budget vận hành và reversal condition.
- Mapping gap MAP-001–MAP-025 tiếp tục là backlog bắt buộc; roadmap approval không đóng chúng.

