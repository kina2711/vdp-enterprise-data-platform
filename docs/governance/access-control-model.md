# Mô hình Access Control

## 1. Policy decision

VDP dùng kết hợp:

`RBAC role + domain + classification + purpose + environment + lifecycle state + time-bound approval`

RBAC đơn thuần không đủ: một analyst có quyền mart không mặc nhiên được xem identity/HR/finance restricted; BI service account không được raw access.

## 2. Personas

| Persona/role | Mục đích | Default scope |
|---|---|---|
| `platform_admin` | platform operation | metadata/config/admin; no routine data browse |
| `data_engineer` | ingest/standardize | raw/staging technical access theo domain/environment |
| `analytics_engineer` | core/mart/test | tokenized/minimized data; restricted qua approved secure path |
| `data_steward_<domain>` | quality/definition/exception | governed views + limited evidence, không platform admin |
| `business_analyst_<domain>` | analysis | published domain marts/semantic only |
| `business_owner_<domain>` | approve/use | published/quality/metadata; restricted details only purpose-approved |
| `bi_service_superset` | render governed BI | allowlisted semantic views, no raw/write |
| `bi_service_powerbi` | optional import/direct query | allowlisted semantic views; export/refresh audit |
| `ml_researcher` | offline feature study | approved `ml_curated`, no raw direct identifier |
| `auditor_readonly` | review evidence | immutable/redacted audit metadata, no mutation |
| `security_privacy` | access/privacy incident | audit/policy/restricted metadata by need |

## 3. Authorization workflow

Requestor → asset/purpose/environment/duration → manager/role eligibility → Data Owner approval → Security/Privacy approval nếu restricted → custodian grant → access test → audit record → expiry/recertification/revoke.

No owner/unknown purpose = deny. Shared human accounts bị cấm. Service accounts có workload identity/secret store, scoped actions và rotation.

## 4. Enforcement layers

- Object store/catalog: deny direct bucket/table mutation ngoài writers.
- Trino/catalog/schema/view: schema/table/column/row policies hoặc secure views.
- PostgreSQL control: separate service/admin/read roles.
- Superset: dataset/role/RLS; disable unnecessary SQL Lab/export cho personas.
- Power BI optional: workspace/dataset/build/RLS/OLS/export controls và gateway/service identity.
- CI/repo: CODEOWNERS, secret scan, environment protection.

UI masking không thay database/serving control; direct query path phải bị chặn ở source.

## 5. Row/column security

RLS theo approved branch/legal entity/domain responsibility, dùng effective-dated assignment nếu historical access cần. CLS/masking cho contact, identity confidence, employee, finance/cost. Aggregation threshold có thể giảm re-identification nhưng không tự declassify.

## 6. Break-glass

Chỉ P0 incident/restore, time-bound, named identity, MFA nếu platform hỗ trợ, reason/ticket, expanded audit, owner/security notification và post-use review. Không dùng break-glass cho phát triển thường ngày.

## 7. Recertification

Trigger: role/assignment change, project exit, purpose end, asset reclassification, incident và periodic review. Orphan grant/unused privileged access/expired exception bị revoke. HR termination simulation phải chứng minh propagation.

## 8. Negative tests

BI cannot read raw/staging; analyst cannot read restricted identity/HR/cost; DE cannot grant itself owner role; expired role loses access; RLS prevents other branch; masked fields remain hidden via export/API; service account cannot interactive login; unauthorized object-store path denied.

