# Cổng chất lượng Phase 6 — Data Governance

**Mã cổng:** G6  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** `ĐÃ ĐẠT — ĐƯỢC CHỦ DỰ ÁN PHÊ DUYỆT`  
**Ngày phê duyệt:** 16/07/2026  
**Bằng chứng phê duyệt:** Phản hồi `CONFIRM PHASE 6` của chủ dự án.  
**Điều kiện sang Phase 7:** Đã thỏa mãn. Owner/legal/NFR items ghi `open` hoặc `blocked_by_owner` vẫn phải đóng trước runtime publication; G6 chỉ phê duyệt control framework, không giả lập authority còn thiếu.

## 1. Gate checklist

| ID | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| G6-01 | G5 và Data Modeling baseline đã được phê duyệt | ĐẠT | Phase 5 quality gate |
| G6-02 | Governance principles, forums, decision rights rõ | ĐẠT | operating model |
| G6-03 | Owner/steward/custodian/consumer và RACI/escalation rõ | ĐẠT | roles/RACI |
| G6-04 | Asset lifecycle/publication/deprecation/retirement enforceable | ĐẠT | asset lifecycle |
| G6-05 | Registry 10 data products có owner/classification/contract/blocker | ĐẠT | `asset-register.yaml` |
| G6-06 | 12 CDE có owner/steward/classification/control | ĐẠT | `critical-data-elements.yaml` |
| G6-07 | Classification/handling/minimization/masking rõ | ĐẠT | classification + masking policies |
| G6-08 | Contract/version/compatibility/change/exception rõ | ĐẠT | contract/change artifacts |
| G6-09 | Metadata/catalog/lineage strategy và validation rõ | ĐẠT | metadata/catalog/lineage artifacts |
| G6-10 | DQ policy/profiling/20 rules/scorecard/runbook rõ | ĐẠT | DQ artifacts |
| G6-11 | Access model/matrix/negative tests rõ | ĐẠT | access artifacts |
| G6-12 | Retention/deletion/legal hold có policy nhưng không bịa legal period | ĐẠT CÓ ĐIỀU KIỆN | owner/legal approval vẫn mở |
| G6-13 | Audit/evidence và governance metrics rõ | ĐẠT | audit + metrics |
| G6-14 | OpenMetadata/Soda optional có trigger; GX ngoài baseline | ĐẠT | catalog/DQ strategy, G3 ADR alignment |
| G6-15 | Traceability tới 25 mapping gaps/risk/model/BI/AI | ĐẠT | traceability CSV |
| G6-16 | Synthetic-only/greenfield/secret/PII boundary được giữ | ĐẠT | policies + DQ-SYN-001 + QA |
| G6-17 | Chủ dự án duyệt D6-001–D6-016 | ĐẠT | `CONFIRM PHASE 6`, ngày 16/07/2026 |

## 2. Quyết định cần phê duyệt

| ID | Quyết định | Trade-off/ảnh hưởng |
|---|---|---|
| D6-001 | Governance control-first, tool-later | Ít UI ban đầu nhưng giảm catalog/DQ toil không có adoption |
| D6-002 | Registry/contracts/policies/owners là desired state trong Git | Audit/diff tốt; cần validators chống drift với runtime |
| D6-003 | Asset states proposed→private→protected→published→deprecated→retired | Publication nghiêm hơn; consumer biết maturity |
| D6-004 | Published asset cần 100% owner, contract, lineage, DQ, access, retention | Tăng work upfront; tránh “SQL chạy = governed” |
| D6-005 | Role accountability tách rõ dù portfolio do một người thực hiện | Self-review có cấu trúc; critical claim cần second-pass evidence |
| D6-006 | Bốn mức classification + highest-upstream inheritance | Có thể hạn chế hơn cần thiết; downgrade cần evidence |
| D6-007 | Synthetic sensitive-like data áp cùng security controls | Test controls thật; vẫn cấm dùng real data |
| D6-008 | CDE registry tập trung controls critical identity/booking/finance/inventory/loyalty/HR/marketing/semantic | Giảm scope mù; cần steward maintenance |
| D6-009 | Contract SemVer + semantic diff; breaking change có migration/deprecation | Release chậm hơn nhưng bảo vệ consumer |
| D6-010 | Metadata baseline dbt + OpenLineage + registry; OpenMetadata deferred theo trigger | Search UI hạn chế lúc đầu; vận hành nhẹ và trung thực |
| D6-011 | DQ baseline dbt/Python/reconciliation; Soda optional, GX không baseline | Ít tool breadth; rule ownership/remediation rõ hơn |
| D6-012 | P0/P1 chặn publish; no silent drop/coerce/zero; score không che critical fail | Có thể giảm availability nhưng bảo vệ correctness/privacy |
| D6-013 | Access dùng RBAC + domain + classification + purpose + environment + time | Policy phức tạp hơn RBAC thuần; least privilege chính xác hơn |
| D6-014 | Tokenize/HMAC/minimize ở early layer; no clear PII/biometric in marts | Hạn chế drill cá nhân; secure workflow nếu thật sự cần |
| D6-015 | Retention period chưa có authority giữ `OWNER_APPROVAL_REQUIRED`; deletion xuyên lineage/cache/backup | Chưa production-ready legal; không bịa compliance |
| D6-016 | Governance đo bằng coverage/effectiveness/MTTR/change/access, không số asset/test/tool | Khó hơn vanity metrics; phản ánh giá trị thực |

## 3. Owner-blocked items không được G6 “hợp thức hóa”

| Item | Owner cần quyết định | Runtime consequence khi chưa đóng |
|---|---|---|
| Identity survivorship/consent/merge | Customer Owner/Steward | Customer identity/360 giữ protected |
| Cash-in/refund/cost/allocation | Finance/Sales/HR | Net margin/cash-in/employee credit không published |
| Booking state/SLA/timezone | Operations | Operational metrics giữ candidate/qualified |
| Loyalty tier/churn/6C/card | Loyalty | Retention/tier/action không published |
| Inventory ownership/FIFO/consignment | Supply/Finance | Inventory valuation/aging giữ protected |
| Ads/Pancake contracts/attribution | Marketing/API Owner | Funnel/ROAS/ROI giữ protected |
| HR access/retention | HR/Privacy | Workforce data restricted, no general BI |
| Legal basis/retention/residency | Privacy/Legal/Owners | Không claim compliance/production retention |
| NFR production volume/SLO/RPO/RTO | Project Owner/Architect | Không claim production scalability/availability |

## 4. Definition of Done Phase 6

- [x] Governance operating model, decision rights, RACI và escalation hoàn chỉnh.
- [x] Asset lifecycle, registry và publication gate được định nghĩa.
- [x] Classification, CDE, handling, masking/tokenization và minimization có policy.
- [x] Data contract, versioning, compatibility, change và exception có machine-readable template.
- [x] Metadata, catalog, lineage levels/confidence/validation có chiến lược.
- [x] DQ dimensions, severity, 20 rules, profiling, scorecard, SLO và incident runbook đầy đủ.
- [x] Access control model và 19 matrix rows có positive/negative validation.
- [x] Retention/deletion/legal hold không đưa ra legal claim thiếu evidence.
- [x] Audit/evidence và governance metrics được định nghĩa.
- [x] 32 traceability controls bao phủ gaps/risk/objectives.
- [x] Synthetic-only và greenfield positioning được giữ.
- [x] Chủ dự án phê duyệt D6-001–D6-016 ngày 16/07/2026.

## 5. Residual risks

| Risk | Mức | Mitigation/next phase |
|---|---|---|
| Một người mô phỏng nhiều governance roles | High | Role-hat evidence, delayed second pass, external review cho critical claim |
| Policy nhiều nhưng chưa runtime enforcement | High | Phase 7/9 map policy→CI/config/test/evidence; không claim implemented |
| Source/business/legal authority thiếu | Critical | Block publication, Phase 8/owner decisions |
| OpenLineage/dbt/BI metadata coverage chưa POC | High | Booking pilot; observed-vs-declared drift metrics |
| Platform RBAC/RLS/masking capability khác nhau | High | Phase 7 POC/negative tests; secure views/fallback |
| Retention/deletion qua Iceberg/backups/BI imports phức tạp | High | Phase 7 restore/deletion drills and architecture review |
| DQ alert overload | Medium | Critical-first rules, suppression/routing, actionability metrics |

## 6. QA đã thực hiện

- Parse `asset-register.yaml`, `critical-data-elements.yaml`, `data-contract-template.yaml`, `quality-rules.yaml`.
- Parse hai CSV; kiểm tra số cột/row và duplicate ID.
- Kiểm tra mọi link trong README và toàn bộ tài liệu governance.
- Đối chiếu 10 asset, 12 CDE, 20 DQ rule, 19 access matrix row, 32 trace controls.
- Kiểm tra lifecycle/owner/classification/contract/retention references và blocker status.
- Quét boundary/secret placeholders; không chứa row thật, credential hoặc embedded Tableau payload.
- Đối chiếu G6 với G1 risks/MAP-001–025, G2 trust boundary, G3 tool ADR, G4 module contract và G5 model/CDE.

## 7. Biên bản phê duyệt

- Chủ dự án đã phản hồi `CONFIRM PHASE 6` ngày 16/07/2026.
- D6-001–D6-016 trở thành governance baseline cho các phase sau.
- Policy approval không đồng nghĩa runtime enforcement; evidence thực thi vẫn là điều kiện publication/release.
- Owner/legal/NFR-blocked items tiếp tục giữ nguyên trạng thái cho tới khi có authority phù hợp.

## 8. Điểm chuyển phase

G6 đã đóng. Phase 7 được phép bắt đầu; chưa được tuyên bố governance controls đã runtime-enforced nếu chưa có implementation/test evidence.
