# Phase 6 — Data Governance

**Mã bộ tài liệu:** VDP-P06-GOV  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt tại G6 ngày 16/07/2026  
**Phạm vi:** Chỉ dành cho VDP greenfield, synthetic-only  
**Accountable:** Project Owner trong bối cảnh portfolio; các vai trò doanh nghiệp được mô phỏng tách biệt để kiểm soát xung đột lợi ích

## 1. Kết quả Phase 6

Phase 6 chuyển governance từ khẩu hiệu thành hệ thống control có thể kiểm thử:

`asset → owner/steward → classification/CDE → contract → lineage → DQ → access/retention → audit → incident/change → evidence`

Một data asset không được gọi là `published` chỉ vì SQL chạy thành công. Nó phải có owner, contract, lineage, critical controls, quyền truy cập, retention, change policy và consumer rõ.

## 2. Nguyên tắc công nghệ

- **Baseline:** registry/policy as code, dbt manifest/catalog/tests/exposures, source/data contracts, OpenLineage events, CI validation và reconciliation ledger.
- **OpenMetadata:** deferred; chỉ bật khi discovery/impact analysis thủ công trở thành bottleneck và có người duy trì connector, ownership, search quality, backup/upgrade.
- **Data Quality:** dbt + Python/contract checks là baseline; Soda là optional POC cho source/raw/operational scan; Great Expectations không nằm trong baseline đã duyệt.
- Catalog tool không thay owner; DQ tool không thay remediation; lineage graph không thay reconciliation.

## 3. Bộ tài liệu

| File | Vai trò |
|---|---|
| [governance-principles-and-operating-model.md](governance-principles-and-operating-model.md) | Nguyên tắc, forum, decision rights và governance workflow |
| [roles-raci-and-escalation.md](roles-raci-and-escalation.md) | Owner/steward/custodian/consumer, RACI và escalation |
| [asset-lifecycle-and-publication.md](asset-lifecycle-and-publication.md) | Vòng đời asset và publish/deprecate/retire gates |
| [asset-register.yaml](asset-register.yaml) | Registry-as-code cho data products trọng yếu |
| [critical-data-elements.yaml](critical-data-elements.yaml) | CDE inventory và controls tối thiểu |
| [classification-and-handling-policy.md](classification-and-handling-policy.md) | Phân loại, labeling và handling theo lớp |
| [data-contract-standard.md](data-contract-standard.md) | Contract bắt buộc, compatibility và enforcement |
| [data-contract-template.yaml](data-contract-template.yaml) | Mẫu machine-readable contract |
| [change-version-and-exception-management.md](change-version-and-exception-management.md) | SemVer, breaking change, waiver/exception và deprecation |
| [metadata-standard.md](metadata-standard.md) | Metadata tối thiểu, naming, provenance và discovery |
| [catalog-and-lineage-strategy.md](catalog-and-lineage-strategy.md) | Catalog/lineage architecture, OpenMetadata trigger |
| [lineage-validation.md](lineage-validation.md) | Lineage levels, validation và impact analysis |
| [data-quality-policy.md](data-quality-policy.md) | DQ dimensions, severity, threshold, enforcement |
| [quality-rules.yaml](quality-rules.yaml) | Rule registry cho các CDE/domain quan trọng |
| [profiling-and-validation-policy.md](profiling-and-validation-policy.md) | Profiling an toàn, baseline/distribution/drift |
| [dq-scorecard-and-slo.md](dq-scorecard-and-slo.md) | Scorecard, SLI/SLO và publish health |
| [dq-incident-and-remediation-runbook.md](dq-incident-and-remediation-runbook.md) | Triage, containment, correction, replay, PIR |
| [access-control-model.md](access-control-model.md) | RBAC + domain + classification + purpose + environment |
| [access-control-matrix.csv](access-control-matrix.csv) | Quyền logic theo persona/zone/classification/action |
| [masking-and-tokenization-policy.md](masking-and-tokenization-policy.md) | Mask/HMAC/tokenize/generalize/suppress rules |
| [retention-deletion-and-legal-hold.md](retention-deletion-and-legal-hold.md) | Retention class, deletion propagation, hold và evidence |
| [audit-and-evidence-policy.md](audit-and-evidence-policy.md) | Audit event, evidence bundle, integrity và review |
| [governance-metrics.md](governance-metrics.md) | Đo coverage, adoption, incident/change/access effectiveness |
| [governance-requirements-traceability.csv](governance-requirements-traceability.csv) | Risk/gap/model → governance control/test/owner |
| [phase-6-quality-gate.md](phase-6-quality-gate.md) | Quality Gate G6 và D6 cần phê duyệt |

## 4. Ranh giới

- Tài liệu định nghĩa target controls, không tuyên bố tổ chức/doanh nghiệp tham chiếu đang áp dụng chúng.
- Role doanh nghiệp trong portfolio là role-hat; cùng một người có thể thực hiện nhưng phải ghi riêng thời điểm self-review, owner approval và independent second-pass đối với critical change.
- Retention pháp lý, lawful basis và business formulas chưa có authority được ghi là `OWNER_APPROVAL_REQUIRED`, không tự gán số năm/quy tắc.
- Không đọc dòng dữ liệu thật; không trích distinct value; không dùng embedded Tableau data.

## 5. Trạng thái chuyển tiếp

G6 đã được phê duyệt. Phase 7 được phép thiết kế runtime enforcement, CI/CD, observability, secrets và recovery; policy vẫn cần implementation evidence trước khi gọi là enforced.
