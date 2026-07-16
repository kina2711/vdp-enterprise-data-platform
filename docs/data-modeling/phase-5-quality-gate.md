# Cổng chất lượng Phase 5 — Data Modeling

**Mã cổng:** G5  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** `ĐÃ ĐẠT — ĐƯỢC CHỦ DỰ ÁN PHÊ DUYỆT`  
**Ngày phê duyệt:** 16/07/2026  
**Bằng chứng phê duyệt:** Phản hồi `CONFIRM PHASE 5` của chủ dự án.  
**Điều kiện sang Phase 6:** Đã thỏa mãn. Business rules gắn `BLOCKED_BY_OWNER` không được coi là đã duyệt chỉ vì G5 đạt; chúng tiếp tục được quản lý ở Phase 6/8 và implementation gate.

## 1. Gate checklist

| ID | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| G5-01 | G4 đã được chủ dự án phê duyệt | ĐẠT | Phase 4 quality gate |
| G5-02 | Layer contract và dependency direction rõ | ĐẠT | `layer-contracts.md` |
| G5-03 | Conceptual model bao phủ end-to-end journey và bounded context | ĐẠT | `conceptual-enterprise-model.md` |
| G5-04 | Fact/dimension/bridge có grain, key, time, additivity | ĐẠT | catalogs + matrix |
| G5-05 | Booking/sale/payment/customer/product/branch/employee/inventory được thiết kế | ĐẠT | fact/dimension/domain mart docs |
| G5-06 | Refund/cancel/delete/late/replay behavior rõ | ĐẠT CÓ ĐIỀU KIỆN | Technical behavior chốt; Finance linkage rule còn mở |
| G5-07 | Customer identity không dùng phone làm enterprise key | ĐẠT | identity model |
| G5-08 | SCD/history/as-of/restatement policy rõ | ĐẠT | SCD/history policy |
| G5-09 | Daily/full/7days/workspace được disposition | ĐẠT | daily redesign |
| G5-10 | Finance/inventory/loyalty ledger và reconciliation equation rõ | ĐẠT CÓ ĐIỀU KIỆN | Owner formulas còn blocked rõ ràng |
| G5-11 | Domain marts hỗ trợ root cause/action và dual BI parity | ĐẠT | `domain-marts.md` |
| G5-12 | Physical/partition/performance blueprint không giả NFR | ĐẠT | physical + performance docs |
| G5-13 | AI-ready có point-in-time/leakage/privacy boundary | ĐẠT | `ai-ready-data-model.md` |
| G5-14 | Traceability tới MAP/risk/objectives | ĐẠT | traceability CSV |
| G5-15 | Không dùng real rows, secret hay legacy output làm truth | ĐẠT | boundary review; chỉ đọc docs sanitize |
| G5-16 | Chủ dự án phê duyệt D5-001–D5-015 | ĐẠT | `CONFIRM PHASE 5`, ngày 16/07/2026 |

## 2. Quyết định cần phê duyệt

| ID | Quyết định | Trade-off/ảnh hưởng |
|---|---|---|
| D5-001 | Dùng canonical event/conformed core trước domain star mart | Thêm lớp integration nhưng tránh source/brand silo |
| D5-002 | Core + marts là DWH logic trên open lakehouse; không dựng DWH vật lý thứ hai | Ít duplication/toil; phụ thuộc Trino/Iceberg POC |
| D5-003 | Không có ODS baseline; current operational view derive từ event | Đơn giản hơn; thêm ODS chỉ khi latency/write-back trigger |
| D5-004 | Kimball star là mart baseline; snowflake/bridge có chọn lọc; không Data Vault baseline | Dễ BI/portfolio; audit phức tạp dùng ledger/SCD chọn lọc |
| D5-005 | Grain/key/time matrix là contract bắt buộc trước khi code model | Tốn thiết kế sớm nhưng chặn double count/date-role lỗi |
| D5-006 | UUID/deterministic namespaced surrogate; identity master ID riêng; phone không là key | Replay ổn định, privacy tốt; cần collision/mapping tests |
| D5-007 | Event/ledger bất biến; current/accumulating/snapshot luôn derive được | Tăng storage/history nhưng audit/replay rõ |
| D5-008 | Signed sale/return/payment movement và explicit original/reversal linkage | Finance analytics đúng hơn; source thiếu link phải vào exception |
| D5-009 | Many-to-many dùng bridge/allocation có method/version/confidence | Tránh nhân dòng; query/model phức tạp hơn |
| D5-010 | Customer identity dùng evidence + stewardship + merge/unmerge ledger | Chậm hơn heuristic phone join; tránh false merge/split |
| D5-011 | Không mang daily/full/7days/backup/tmp/pivot sang làm layer; chỉ snapshot có business grain | Giảm table sprawl; cần parity/replay proof |
| D5-012 | Superset/Power BI dùng chung semantic contract và parity tests | Thêm test nhưng loại bỏ metric drift |
| D5-013 | Partition/materialization/retention là hypothesis cần POC/NFR/legal gate | Không đưa ra con số production giả; quyết định vật lý muộn hơn |
| D5-014 | Reconciliation ledger và critical publish gate là phần bắt buộc của model | Tăng implementation effort; đổi lại có bằng chứng correctness |
| D5-015 | AI/ML zone chỉ gồm point-in-time curated datasets; chưa feature store/model training | Đúng scope, giảm vận hành; vẫn sẵn sàng mở rộng |

## 3. Những điều G5 không phê duyệt thay Business Owner

| Blocker | Owner | Artifact bị giữ ở candidate/protected | Closure evidence |
|---|---|---|---|
| Cash-in/service wage/employee credit | Finance/HR | allocation facts/marts | formula, denominator, effective date, control totals, sign-off |
| Refund-original linkage fallback | Finance/Sales | net sales/customer lifecycle | key hierarchy, ambiguous policy, scenario UAT |
| Customer match/survivorship/consent | Customer Steward | customer 360/attribution | identity policy + synthetic truth-set acceptance |
| Booking-sale/marketing attribution | Operations/Marketing | funnel/ROAS | eligibility window, model/version, unmatched treatment |
| Tier/churn/6C/loyalty policy | Loyalty Owner | tier/retention/CLV | rule catalog + effective date + approval |
| COGS/operating cost/net margin | Finance | profitability/ROI | source authority, completeness threshold, allocation rule |
| Inventory opening/FIFO/consignment | Inventory/Finance | aging/turnover/consolidated stock | ownership/cost/reversal policy |
| Currency/timezone/cut-off | Finance/Architect | cross-domain period metrics | authority + tested conversion/cut-off rules |
| Retention/privacy/legal basis | Governance/Legal | raw/PII/history retention | approved policy in Phase 6 |

## 4. Definition of Done Phase 5

- [x] Layer, conceptual, logical và physical blueprint có ranh giới rõ.
- [x] Danh mục 28 fact và 26 dimension/bridge logic được định nghĩa.
- [x] Grain/key/time/additivity/publication status có machine-readable matrix.
- [x] Identity, SCD, CDC, late/delete/replay và schema evolution có policy.
- [x] Bảng daily/full/7days/workspace được redesign, snapshot hợp lệ có contract.
- [x] Marts bao phủ Operations, Customer/Loyalty, Finance, Inventory, Marketing, CSKH, Workforce và Executive.
- [x] Reconciliation, partition/performance, naming, AI-ready và traceability đầy đủ.
- [x] Unknown/business blocker không bị nâng thành fact.
- [x] Real-data và greenfield boundary được giữ.
- [x] Chủ dự án phê duyệt D5-001–D5-015 ngày 16/07/2026.

## 5. Residual risks

| Risk | Mức | Mitigation/next gate |
|---|---|---|
| Source view/join/PK/type chưa có authority | Critical | Phase 8 STM + source owner; không code join authoritative trước evidence |
| Scope 28 facts rộng hơn MVP | High | Implementation ưu tiên Booking vertical slice; catalog là target, không build ngang |
| Iceberg MERGE/type/UUID behavior chưa POC | High | Phase 3 POC/Phase 9 implementation benchmark; giữ logical contract ổn định |
| Identity stewardship một người mô phỏng nhiều vai | High | Synthetic truth set, review checklist, explicit queue/SLA |
| Cost/timezone/currency/retention chưa chốt | Critical | Block affected publication; Phase 6/8 owner gates |
| Snapshot restatement tạo compute cost | Medium | Bounded partitions, close policy, monitor/rebenchmark |
| Dual BI tăng test/ops | Medium | Superset baseline; Power BI optional profile; canonical semantic contract |

## 6. QA đã thực hiện

- Kiểm tra toàn bộ file Phase 5 tồn tại và liên kết README hợp lệ.
- Parse hai CSV và kiểm tra số cột đồng nhất.
- Kiểm tra grain assets không trùng tên, fact matrix có primary time/publication status.
- Quét từ khóa boundary: không có hướng dẫn import/copy real dataset; không chứa credential.
- Đối chiếu D5 với G1 mapping gaps, roadmap G5, G3 ADR và G4 module contract.

## 7. Biên bản phê duyệt

- Chủ dự án đã phản hồi `CONFIRM PHASE 5` ngày 16/07/2026.
- D5-001–D5-015 trở thành đường cơ sở bắt buộc cho các phase sau.
- Owner-blocked rules vẫn phải có bằng chứng phê duyệt riêng; G5 không thay quyền của Business/Data Owner.
- Mọi thay đổi phá vỡ grain/key/time/history/publication contract phải theo change control và ADR phù hợp.

## 8. Điểm chuyển phase

G5 đã đóng. Phase 6 được phép bắt đầu; việc phê duyệt model design không đồng nghĩa model runtime hoặc data product đã production-ready.
