# Roadmap tổng thể Enterprise Data Platform VDP

**Phiên bản:** 1.0  
**Trạng thái:** Đã được chủ dự án phê duyệt ngày 16/07/2026  
**Ngày lập:** 16/07/2026  
**Đường cơ sở đầu vào:** Phase 1 đã được phê duyệt ngày 16/07/2026  
**Khoảng thời gian kế hoạch:** 20/07/2026–04/07/2027  
**Giả định năng lực:** một người thực hiện chính, 15–20 giờ/tuần; nếu làm toàn thời gian có thể nén còn khoảng 24–30 tuần nhưng không được bỏ cổng chất lượng  
**Owner:** Project Owner kiêm Lead Architect; business owner/steward giả lập hoặc stakeholder thực tế xác nhận định nghĩa nghiệp vụ

## 1. Tóm tắt điều hành

VDP hiện là tập hợp pipeline theo brand/chức năng, không phải một warehouse thống nhất. Airflow đang đồng thời làm ingestion, transform, destructive refresh, data mart và reverse ETL; PostgreSQL staging đang trộn raw, standardized, history, workspace và serving; các business rule quan trọng còn nằm trong Tableau Prep và Excel. Bài toán ưu tiên vì vậy không phải “cài Kafka/Spark/Iceberg”, mà là khôi phục source authority, grain, change semantics, identity, metric ownership và khả năng replay/reconciliation.

Roadmap áp dụng chiến lược **architecture-first nhưng delivery theo vertical slice**:

1. Khóa ranh giới dữ liệu thật, hoàn tất current-state evidence và các khoảng trống source-to-target.
2. Chốt business decisions, NFR và ADR trước khi chọn stack.
3. Tạo synthetic OLTP độc lập, có PK/FK, lifecycle, CDC, late data và invalid scenarios.
4. Xây một luồng end-to-end Booking → Check-in → Service → Sale → Payment/Cash-in → Employee Allocation.
5. Mở rộng theo thứ tự Customer/Loyalty → Finance/Inventory → Marketing; Executive dashboard chỉ xuất hiện sau khi metric domain đã được reconcile.
6. Governance, security, testing, metadata và observability chạy xuyên suốt, không chờ đến cuối.

**Khuyến nghị kiến trúc sơ bộ, chưa phải quyết định:** giữ Airflow + dbt làm lõi orchestration/transformation; dùng CDC/Kafka cho một vertical slice có giá trị replay/event-driven; batch/incremental cho nguồn không cần near-real-time; Superset trên governed marts; trì hoãn Spark, Iceberg, Cube và full OpenMetadata/GX stack cho tới khi ADR chứng minh giá trị so với chi phí vận hành.

## 2. Phạm vi và ngoài phạm vi

### Trong phạm vi

- BA: BRD, SRS, BPMN, use case, CRUD, glossary, business rules, source-to-target mapping.
- Data engineering: synthetic OLTP, batch/API ingestion, CDC, replay, deletes, schema evolution.
- Analytics engineering: standardization, integration, dimensional models, marts, semantic metrics.
- DataOps: local Compose, CI/CD, tests, secrets, monitoring, logging, alerts, backup/restore, DR evidence.
- Governance: ownership, classification, contracts, catalog/lineage, DQ, retention, audit.
- Analytics: Operations/Booking, Customer/Loyalty, Finance, Inventory, Sales/Marketing và Executive decision support trên Superset và/hoặc Power BI theo ADR.
- AI/ML preparation: point-in-time-correct curated datasets và feature-ready contracts; không huấn luyện model.

### Ngoài phạm vi

- Import/copy dữ liệu thật vào platform mới.
- Migration, modernization tại chỗ, thay thế hoặc “đập đi xây lại” hệ thống cũ. Platform này là một sản phẩm greenfield độc lập do chủ dự án tự thiết kế và xây dựng; artifact cũ chỉ là nguồn tham khảo để hiểu domain, anti-pattern và yêu cầu giả lập.
- Tuyên bố hệ thống mới là bản nâng cấp, phiên bản kế nhiệm hoặc hệ thống sẽ cutover từ estate cũ.
- Tuyên bố HA/production thực tế chỉ dựa trên Docker Compose local.
- Xây ML model, churn prediction hoặc recommendation model.
- Migrate nguyên trạng bảng `daily`, `7days`, `full`, `backup`, `tmp`, `pre_join`, pivot hoặc Tableau flow.
- Tích hợp production credential/API thật khi chưa có quyền, contract và security approval.

## 3. Evidence và khoảng trống ảnh hưởng roadmap

| Evidence hiện có | Ý nghĩa cho roadmap | Khoảng trống cần đóng |
|---|---|---|
| 38 DAG; 17 dùng wall-clock, 16 destructive refresh, 8 có hard-coded fallback | Cần inventory load semantics, tách orchestration khỏi SQL và chuẩn hóa idempotency | Source owner, production volume, SLA, retry/backfill thực tế |
| 83 DDL; 79 không có parsed PK/constraint, 54 chứa cột cần privacy classification | Contract, keys, type và security phải đi trước mart | PK/FK authoritative và retention policy |
| 887 OLTP + 83 staging structural profiles | Đủ để thiết kế schema giả và relationship hypotheses | View definitions/SQL join OLTP → staging còn thiếu; 166 relation chỉ là hypotheses |
| 7 Tableau package, 1.193 nodes | Có migration inventory cho calculation/join/filter | KPI owner, formula approval và control total |
| Journey lead → booking → check-in → service → sale → payment → allocation | Có vertical slice xuyên domain khả thi | Event state, refund/cancel, cash-in và employee allocation rule cần xác nhận |
| Ads/Pancake/ERP cost được định hướng | Marketing margin analytics có giá trị | Access, taxonomy, attribution window, COGS và operating-cost allocation chưa chốt |

## 4. Nguyên tắc sequencing

- **Tuần tự bắt buộc:** business decision/NFR → source authority & grain → ADR → contract/model → ingestion → reconciliation → semantic metric → dashboard/action.
- **Có thể song song:** BA discovery với current-state inventory; CI foundation với synthetic generator; dashboard wireframe với mart development sau khi KPI được duyệt; metadata/lineage với model development.
- **Không được song song sai dependency:** dashboard calculation trước metric approval; CDC connector trước source change semantics; Customer 360 trước identity policy; net margin trước COGS/cost allocation; Executive dashboard trước domain reconciliation.
- **Critical path:** source mapping/NFR → architecture ADR → repository foundation → synthetic OLTP → ingestion/CDC → canonical identity & conformed dimensions → Booking vertical slice → governed metrics → decision dashboard → recovery/security hardening.

## 5. Workstreams xuyên suốt

| Workstream | Bắt đầu | Kết thúc | Trách nhiệm chính |
|---|---:|---:|---|
| Enterprise architecture & ADR | W01 | W50 | Context/NFR, decision matrix, target/deployment architecture, review và evolution |
| Business analysis & domain | W01 | W45 | Process, glossary, rules, mapping, acceptance và stakeholder validation |
| Data engineering | W08 | W43 | Synthetic sources, CDC/batch/API, raw/standardized, replay/backfill |
| Analytics engineering | W13 | W45 | dbt staging/integration, fact/dim, mart, reconciliation, semantic metrics |
| Data governance & security | W01 | W50 | Boundary, ownership, classification, contracts, DQ, lineage, access, audit |
| DataOps/SRE | W07 | W50 | Compose, CI/CD, observability, secrets, SLO, backup/restore/DR |
| BI & decision support | W22 | W46 | KPI tree, wireframe, Superset, diagnostic drill, action workflow |
| AI/ML data preparation | W42 | W47 | Feature-ready, point-in-time correctness, leakage controls, dataset contract |
| Documentation & portfolio evidence | W01 | W50 | Decision log, runbooks, diagrams, demos bằng synthetic data, learning narrative |

## 6. Phase-gate roadmap

Các phase dưới đây là **gate quản trị**, không phải silo tuần tự. BA, governance, testing và DataOps bắt đầu sớm rồi được formalize tại gate tương ứng.

| Gate | Thời gian | Mục tiêu | Deliverables trọng tâm | Prerequisites / dependency | Vai trò chủ trì | Definition of Done và success signal |
|---|---|---|---|---|---|---|
| G0 — Mobilize & data boundary | W01 | Khóa scope, dữ liệu, ownership, status và cách ra quyết định | Charter, RACI, data-boundary policy, RAID log, document register | Workspace fingerprint `MATCH` | Architect, Governance, DataOps | Không có data thật đi vào target; repo decision log hoạt động; owner cho từng workstream |
| G1 — Phase 1 hiện trạng | Đã hoàn tất 16/07/2026 | Hoàn tất assessment và gap map dựa trên bằng chứng | Current architecture, source/DAG/DDL/Tableau inventory, anti-pattern register, unknown mapping backlog | Fingerprint `MATCH` | Architect, DE, AE, BA, Governance | **ĐẠT:** 38 DAG/83 DDL/7 flow được disposition; artifact trọng yếu đã đọc sâu; unknown không bị biến thành fact |
| G1.5 — Phê duyệt roadmap | Đã hoàn tất 16/07/2026 | Thống nhất scope, sequencing, capacity và critical path | Master roadmap, milestone backlog, Gantt, risk/capacity scenarios | G1 đã đạt | Architect, Project Owner | **ĐẠT:** roadmap và A-001–A-006 được chủ dự án xác nhận; Phase 2 được phép bắt đầu |
| G2 — Target architecture | W05–W08 | Thiết kế business→information→data→application→technology→deployment | Context, capability, logical data flow, trust boundaries, environment/deployment diagrams | Source authority + NFR draft | Enterprise/Data/Solution Architect, Security | Logical design, NFR, trust boundary và failure/recovery path được review |
| G3 — Technology/ADR | W07–W10 | Chọn minimum justified stack, ghi reversal conditions | ADR orchestration, CDC/event bus, storage/table format, query, DQ/catalog, semantic/BI | G2 | Architect, DE, DataOps, Governance, BI | Mỗi lựa chọn có alternatives, cost/toil, exit criteria; Spark/Iceberg/Cube không được mặc định |
| G4 — Repository & engineering contract | W08–W12 | Tạo modular repo và quality gates | Folder contract, configuration hierarchy, coding/naming/versioning, CI skeleton | G3 core decisions | DataOps, DE, AE | Clean checkout chạy lint/unit/contract checks; secrets không nằm trong code |
| G5 — Data architecture/modeling | W09–W17 | Chốt layers, canonical entities, grains, keys, event time, history và reconciliation | Conceptual/logical model, source contract, identity policy, fact/dim specs, daily-table disposition | G1 mappings + G2/G3 | Data Architect, AE, BA, Steward | Booking/sale/payment/customer/product/shop/employee grains được duyệt; late/delete/refund handling rõ |
| G6 — Governance design | W06–W18 | Biến governance thành control có thể kiểm thử | Ownership, classification, contract template, DQ policy, lineage, retention, access model | G0; evolves with G5 | Governance, Security, DE/AE | Critical data elements có owner/steward/rule; PII access/masking/audit được định nghĩa |
| G7 — DataOps design | W07–W18 | Chốt môi trường, test pyramid, SLO, alert và recovery | Dev/test/prod contract, CI/CD, observability spec, backup/DR, runbooks | G3/G4 | DataOps/SRE, Security | Pipeline SLO, RPO/RTO, alert owner và restore test plan có acceptance criteria |
| G8 — BA traceability | W01–W20 | Formalize nghiệp vụ và mapping xuyên lifecycle | BRD/SRS, BPMN, use case, CRUD, glossary, rule catalog, STM, RTM | Domain interviews/evidence | BA Lead, Owners, Architect | Requirement → rule → source → model → test → KPI trace được cho vertical slice |
| G9 — Analytics design | W16–W26 | Thiết kế decision products trước khi dashboard build | KPI/driver tree, mart/semantic spec, wireframe, diagnostic/action path | G5 grain + G8 rules | BI/Analytics Architect, AE, BA | KPI owner phê duyệt; reconciliation và root-cause navigation có test/acceptance |
| G10 — Executable implementation plan | W20–W26 | Baseline backlog theo code/docs/evidence | Detailed milestones, file register, estimates, dependency, release plan | G2–G9 đủ cho MVP | Architect, Leads | Mỗi milestone có scope/file/DoD/risk/evidence; critical path có capacity owner |

## 7. Các làn sóng triển khai sau cổng

| Wave | Tuần | Business outcome | Phạm vi | Exit evidence |
|---|---:|---|---|---|
| E1 — Engineering foundation | W08–W14 | Có môi trường reproducible và CI đáng tin cậy | Repo, Compose profiles, config/secrets, test harness, observability baseline | Một lệnh dựng/teardown; health checks; CI xanh; không secret/data thật |
| E2 — Synthetic enterprise source | W09–W17 | Có dữ liệu giả độc lập đủ mô phỏng domain và change | MySQL synthetic OLTP, seed/config/scenario, PK/FK, CDC/SCD/late/delete | Deterministic; integrity tests; provenance assertion; scale profiles |
| E3 — Ingestion & replay | W13–W22 | Có initial load + incremental/CDC + batch/API chuẩn hóa | Debezium/Kafka path cho vertical slice; batch/API framework cho phần còn lại; DLQ/replay | Insert/update/delete/tombstone/restart/replay/schema-change test pass |
| E4 — Core integration & Booking MVP | W18–W30 | Chứng minh luồng end-to-end có reconciliation | Customer identity v1, conformed product/shop/employee, booking/check-in/service/sale/payment/allocation facts | Source-to-mart control totals; late/refund/cancel tests; operational dashboard UAT |
| E5 — Customer/Loyalty | W27–W36 | Hỗ trợ retention, RFM, tier, service card và renewal decisions | Customer 360 governed, lifecycle/cohort/RFM/CLV descriptive marts, loyalty economics | Identity collisions handled; effective dates; margin basis; action queue validated |
| E6 — Finance/Inventory | W32–W42 | Hỗ trợ margin/debt và stock exception decisions | AR/cash-in/gross-net margin; stock movement/position/aging/reorder marts | Finance/stock control totals; signed returns; snapshot rationale; exception owner |
| E7 — Marketing attribution | W37–W45 | Đo lead→booking→sale→margin và budget allocation | Ads/Pancake/ERP contracts, taxonomy, attribution, cost/margin mart | Platform vs reconciled conversion separated; attribution window/version explicit |
| E8 — Executive, AI-ready & release | W42–W50 | Có cross-domain decision layer và release evidence | Executive dashboard, feature-ready datasets, performance/security/DR, portfolio docs | Domain KPI reconcile; PIT/leakage tests; restore drill; final architecture review |

## 8. Thứ tự triển khai domain và lý do

1. **Booking/Operations:** lifecycle trung tâm đã xuất hiện trong DAG/Tableau/domain docs; tạo giá trị vận hành, có drill đến booking và buộc giải quyết event time/SLA.
2. **Customer/Loyalty:** tái sử dụng booking/sale/payment; giải quyết identity, tier effective date, service card, retention và 6C trước khi marketing attribution.
3. **Finance & Inventory:** cần sale/refund/product/shop đã chuẩn hóa; finance còn cần cash-in, COGS/cost allocation; inventory cần movement vs position và legitimate snapshot.
4. **Marketing:** xếp sau vì Ads access, Pancake conversion, ERP COGS/operating cost và attribution contract còn thiếu. Có thể làm contract/wireframe sớm, nhưng không publish ROI/net margin sớm.
5. **Executive:** chỉ tổng hợp metric đã approved/reconciled; không phải dashboard KPI wall độc lập.

## 9. Các điểm quyết định công nghệ

| Capability | Baseline để đánh giá | Phương án được đề xuất thử trước | Điều kiện nâng cấp |
|---|---|---|---|
| CDC/event streaming | Debezium + Kafka-compatible broker cho một vertical slice | Giữ vì mục tiêu học CDC, replay và nhiều consumer; không CDC hóa mọi nguồn | Chỉ mở rộng khi freshness/replay/decoupling có owner và SLO |
| Transformation | dbt + SQL trên engine đã chọn | Mặc định cho standardization/integration/mart | Thêm Spark khi benchmark chứng minh SQL engine không đáp ứng volume/latency |
| Storage | PostgreSQL/warehouse đơn giản so với MinIO+Iceberg | ADR/POC so sánh, không mặc định Lakehouse | Iceberg khi cần multi-engine, time travel, scale/file economics đủ rõ |
| Orchestration | Airflow hiện có so với Dagster | Ưu tiên Airflow nếu migration/skill/operations fit | Đổi khi asset-centric observability/dev UX mang lợi ích lớn hơn migration cost |
| Semantic & BI | Canonical dbt/SQL metric contracts; Superset là OSS default; Power BI là enterprise option | Superset dùng governed datasets; Power BI dùng source-controlled semantic model/report khi license và deployment path được duyệt | Cube/MetricFlow chỉ khi cần shared metric API; dual BI chỉ được release khi metric-parity tests pass |
| DQ/catalog | dbt tests + contract checks trước | Tăng dần Soda/GX và OpenMetadata sau stable assets | Khi owner có khả năng vận hành, lineage/alert remediation được dùng thực tế |
| Observability | Component-native metrics/logs + Prometheus/Grafana baseline | Loki chỉ khi log volume/search/use case đủ rõ | Bổ sung tracing/central logging theo incident evidence |

## 10. Luồng phụ thuộc

```mermaid
flowchart LR
    A["G0: Scope and real-data boundary"] --> B["G1: Current-state evidence"]
    A --> C["BA and NFR discovery"]
    B --> D["G1.5: Approved roadmap"]
    C --> E["G2: Target architecture"]
    B --> E
    E --> F["G3: Technology ADRs"]
    F --> G["G4: Repo and DataOps foundation"]
    C --> H["G5/G8: Grain, identity, rules and mappings"]
    G --> I["E2: Synthetic OLTP and scenarios"]
    H --> I
    I --> J["E3: CDC, batch, replay and contracts"]
    J --> K["E4: Core integration and Booking MVP"]
    H --> K
    K --> L["Governed semantic metrics"]
    L --> M["Operations decision dashboard"]
    K --> N["E5: Customer and Loyalty"]
    N --> O["E6: Finance and Inventory"]
    O --> P["E7: Marketing attribution"]
    P --> Q["E8: Executive and AI-ready products"]
    R["Governance, security, quality, lineage"] -. continuous .-> J
    R -. continuous .-> K
    R -. continuous .-> Q
    S["CI/CD, observability, backup and DR"] -. continuous .-> G
    S -. continuous .-> Q
```

## 11. Gantt đường cơ sở

```mermaid
gantt
    title VDP roadmap baseline — solo part-time 15–20h/week
    dateFormat  YYYY-MM-DD
    axisFormat  %b %Y

    section Discovery and decisions
    G0 Mobilize and boundary                 :g0, 2026-07-20, 1w
    G1 Current-state and mapping gaps        :g1, 2026-07-20, 5w
    BA NFR source authority                  :ba, 2026-07-27, 8w
    G1.5 Roadmap approval                    :g15, after g1, 2w
    G2 Target architecture                   :g2, 2026-08-17, 4w
    G3 Technology ADR and POC plan           :g3, 2026-08-31, 4w

    section Foundation
    G4 Repository CI and DataOps skeleton    :g4, 2026-09-07, 5w
    G5 Core data architecture and identity   :g5, 2026-09-14, 9w
    Governance security and contracts        :gov, 2026-07-20, 46w
    E2 Synthetic enterprise source           :e2, 2026-09-14, 9w

    section Pipelines and core model
    E3 CDC batch API and replay               :e3, 2026-10-12, 10w
    Core standardized integration            :core, 2026-11-09, 9w
    E4 Booking operations vertical slice      :e4, 2026-12-07, 12w

    section Analytics domains
    E5 Customer and Loyalty                   :e5, 2027-01-25, 10w
    E6 Finance and Inventory                  :e6, 2027-03-01, 11w
    E7 Marketing attribution                  :e7, 2027-04-05, 9w
    Semantic and decision dashboards          :sem, 2027-01-18, 19w

    section Release
    E8 AI-ready curated datasets              :ai, 2027-05-03, 6w
    Security performance restore and DR       :hard, 2027-05-17, 6w
    Executive dashboard and portfolio release :rel, 2027-06-07, 4w
```

## 12. RACI định hướng

| Activity | Architect | DE | AE | DataOps | Governance/Security | BA/Domain Owner | BI/Analytics |
|---|---|---|---|---|---|---|---|
| Architecture/ADR | A/R | C | C | C | C | C | C |
| Source contract/CDC | A | R | C | C | C | C | I |
| Grain/model/metric | A | C | R | I | C | C/A nghiệp vụ | R metric/BI |
| CI/CD/observability/DR | A | C | C | R | C | I | I |
| Governance/security | C | C | C | C | A/R | C | I |
| BRD/rules/STM/UAT | C | C | C | I | C | A/R | C |
| Dashboard/action workflow | C | I | R | I | C | A nghiệp vụ | R |

Trong portfolio solo, một người có thể giữ nhiều vai trò nhưng phải ghi rõ “mũ vai trò” tại mỗi approval để tránh tự nghiệm thu không kiểm soát.

## 13. Rủi ro ưu tiên và biện pháp giảm thiểu

| ID | Risk | Probability | Impact | Mitigation / trigger | Owner |
|---|---|---:|---:|---|---|
| R01 | Thiếu OLTP view definitions làm lineage không đầy đủ | High | High | Gap register; validate source owner; không claim confirmed mapping | Architect/BA |
| R02 | Scope quá lớn cho solo portfolio | High | High | Booking MVP trước; WIP limit 1 domain; optional technology gates | Project Owner |
| R03 | Over-engineering Kafka/Spark/Iceberg/Cube/catalog stack | High | High | ADR + POC + reversal condition; chỉ productionize capability có consumer/SLO | Architect |
| R04 | Dùng nhầm dữ liệu thật | Medium | Critical | Path guard, provenance assertion, CI secret/data scan, synthetic-only runtime | Governance/DataOps |
| R05 | Customer phone bị dùng như enterprise key | High | High | Identity policy, source keys, collision queue, survivorship và consent | Data Architect/Steward |
| R06 | KPI không reconcile do date/grain/refund/cash-in | High | High | Metric contract, signed facts, multi-date roles, control totals, owner approval | AE/Finance Owner |
| R07 | Marketing ROI sai vì attribution/cost thiếu | High | High | Tách platform vs reconciled conversion; version attribution; block publish net margin | Marketing/Finance |
| R08 | Compose bị hiểu nhầm là production HA | Medium | Medium | Ghi environment boundary; production deployment diagram và DR riêng | DataOps |
| R09 | Tableau logic migration mất rule | Medium | High | Node-level migration register, dual-run synthetic fixtures, reconciliation | AE/BI |
| R10 | Governance tools tạo toil nhưng không adoption | Medium | Medium | Control-first/tool-later; owner/remediation workflow trước catalog rollout | Governance |

## 14. Definition of Done toàn chương trình

- [ ] Toàn bộ runtime/test/demo chỉ sử dụng synthetic data độc lập; có automated provenance checks.
- [ ] Mỗi published asset có grain, keys, event/processing time, owner/steward, classification, contract, lineage, DQ, retention và access policy.
- [ ] Initial load, incremental/CDC, update/delete, late/out-of-order, replay, backfill và schema change có evidence.
- [ ] Booking vertical slice và từng domain mart reconcile với synthetic source control totals.
- [ ] Tableau logic được disposition: migrate, redefine, presentation-only hoặc retire; không còn business ETL không governed trong BI.
- [ ] KPI có owner, version, formula, time basis, exclusions, thresholds và diagnostic/action path.
- [ ] CI/CD, secrets, observability, alerts, runbooks, backup/restore và DR exercise có bằng chứng chạy.
- [ ] Security/architecture/governance review đạt hoặc exception có owner, expiry và mitigation.
- [ ] AI-ready datasets có point-in-time correctness, leakage controls và contract; không chứa heuristic prediction giả.
- [ ] Documentation, diagrams, ADR, traceability và portfolio demo đồng bộ với code release.
- [ ] Root `README.md`, release note và portfolio case study định vị rõ đây là hệ thống greenfield độc lập, dùng synthetic data; không mô tả là migration, replacement hoặc rebuild của hệ thống tham chiếu.

## 15. Chỉ số thành công

- 100% critical published assets có owner, contract, lineage và automated quality checks.
- 100% pipeline MVP pass replay/idempotency/delete/late-data scenarios.
- 100% KPI trên dashboard reconcile với governed mart trong tolerance được duyệt.
- Không có real-data file/value hoặc secret trong target repo, image, fixture, log và demo.
- Booking exception dashboard giảm thời gian xác định đối tượng/nguyên nhân/hành động trong UAT scenario so với KPI-only baseline.
- Restore drill đạt RPO/RTO đã phê duyệt; critical alerts có owner/runbook và không tạo duplicate storm.
- Một clean machine có thể dựng môi trường, sinh dữ liệu, chạy pipeline, test và mở dashboard theo runbook.

## 16. Các giả định cần phê duyệt

| Assumption | Impact | Validation needed |
|---|---|---|
| Solo part-time 15–20h/tuần | Quyết định Gantt 50 tuần | Xác nhận capacity và ngày bắt đầu |
| Booking/Operations là MVP đầu tiên | Quyết định thứ tự model/dashboard | Business priority approval |
| MySQL synthetic OLTP được phép mô phỏng nguồn | Ảnh hưởng generator và Debezium POC | Architecture approval |
| Near-real-time chỉ cần cho selected events | Giới hạn Kafka/CDC scope | Freshness/SLA per decision |
| Superset là BI target OSS đầu tiên; Power BI là lựa chọn bổ sung | Ảnh hưởng semantic model, DAX/RLS, license, gateway, CI/CD và dashboard files | BI ADR chọn Superset-only, Power BI-only hoặc dual BI per environment |
| Ads/Pancake/ERP cost contract có thể có trước W37 | Ảnh hưởng Marketing wave | Access owner và fallback dataset contract |

## 17. Cổng tiếp theo

G1.5 đã được chủ dự án phê duyệt ngày 16/07/2026. Sáu assumption A-001–A-006 trở thành baseline kế hoạch; DEC-POS-001 là yêu cầu bắt buộc. Cổng hiện tại chuyển sang **G2 — kiến trúc tổng thể**. Phase 2 phải chốt hoặc ghi owner cho NFR tối thiểu—volume/change rate, freshness, availability, RPO/RTO, retention, concurrency, privacy và operating capacity—trước mọi ADR công nghệ của Phase 3.
