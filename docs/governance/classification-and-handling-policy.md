# Chính sách Phân loại và Xử lý Dữ liệu

## 1. Classification levels

| Level | Định nghĩa VDP | Ví dụ synthetic | Default handling |
|---|---|---|---|
| `public` | Công khai có chủ đích, không gây hại | calendar dimension, tài liệu đã publish | read rộng; integrity/version vẫn bắt buộc |
| `internal` | Nội bộ, không nhạy cảm trực tiếp | taxonomy, non-sensitive config | authenticated roles; không public export mặc định |
| `confidential` | Business/behavioral data có thể gây hại | booking, sales, inventory, campaign, customer segment | domain access, masking/generalization, audit theo risk |
| `restricted` | Direct identifier, identity mapping, finance/HR/biometric/security | phone/email evidence, cash-in, employee, FaceID reference | explicit purpose/owner approval, strong isolation, column/row control, audit |

`inherits_upstream` lấy mức cao nhất của data lineage nếu chưa có approved declassification. Aggregate không tự động trở thành public.

## 2. Classification dimensions

Ngoài sensitivity level, mỗi asset/field cần tags:

- data subject: customer/employee/partner/none;
- domain: operations/customer/finance/inventory/marketing/HR;
- type: identifier/contact/behavior/financial/biometric-like/security/operational;
- purpose: operations/analytics/finance/marketing/support/research;
- residency/legal basis: `OWNER_APPROVAL_REQUIRED` nếu chưa biết;
- retention class;
- criticality tier.

## 3. Handling matrix

| Control | Public | Internal | Confidential | Restricted |
|---|---|---|---|---|
| Authentication | optional only for published docs | required | required | required + dedicated role |
| Encryption transit/at rest | required platform default | required | required | required; key/access separation where feasible |
| BI access | allowed published | role-based | domain/RLS/masking | secure view only; generally excluded |
| Export/download | allowed by license/policy | logged | owner-approved/limited | disabled by default, explicit exception |
| Non-prod | synthetic only | synthetic only | synthetic only | synthetic sensitive-like only, no copied real rows |
| Logs | no payload by default | IDs bounded | redact identifiers | no payload/direct identifier |
| Audit | change history | grants/change | grants/query/export | grant/query/export/admin/deletion |
| Retention | owner-defined | owner-defined | policy class | minimum approved + deletion evidence |

## 4. Zone rules

- `raw_restricted`: clear source-shaped sensitive fields only when required by synthetic use case; narrow service access.
- `staging`: normalize, classify and tokenize; cleartext propagation explicitly allowlisted.
- `core`: enterprise keys and minimized attributes; restricted identity bridge isolated.
- `marts/semantic`: no direct contact/biometric/credential; use coarse/generalized attributes.
- `ml_curated`: purpose-specific, point-in-time, feature allowlist; restricted attributes excluded unless separately approved.

## 5. Automatic classification

Name/type pattern scan only proposes classification. Steward confirms. A field named `code` may be voucher token or harmless taxonomy; a harmless name may contain PII. CI blocks unknown classification on published assets and prevents sensitivity downgrade without approval.

## 6. Special VDP cases

- Phone/email: restricted evidence, never enterprise key.
- FaceID/biometric: templates/images stay outside analytical scope; match result minimized.
- Voucher/service-card code: tokenized restricted identifier if usable to redeem value.
- Finance/cost/payroll: restricted even when synthetic, to test segregation.
- Dashboard drill-through: tokenized booking/order/customer references, not direct contact.

## 7. Classification review

Review on new field/source, purpose change, lineage change, incident, legal/policy update and at least annually in enterprise simulation. Downgrade needs owner + security/privacy evidence; upgrade can be immediate.

