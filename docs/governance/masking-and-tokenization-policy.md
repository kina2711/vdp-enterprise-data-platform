# Chính sách Masking, Tokenization và Data Minimization

## 1. Kỹ thuật và use case

| Kỹ thuật | Dùng khi | Không dùng khi |
|---|---|---|
| Suppression | field không cần downstream | consumer thật sự cần approved detail |
| Static/dynamic masking | người dùng cần nhận biết format/last chars | key/join cần ổn định hoặc export uncontrolled |
| HMAC tokenization | join/dedupe evidence có secret key | hiển thị clear value; không dùng SHA plain cho phone |
| Vault/reference token | reversible lookup có approved workflow | broad analytics |
| Generalization | age/region/time bucket | exact operation cần thiết |
| Aggregation/minimum cohort | dashboard trend | drill cá nhân/low count |
| Encryption | storage/transport protection | không thay access control/minimization |

## 2. Field disposition

| Field class | Raw restricted | Staging | Core | Mart/Semantic |
|---|---|---|---|---|
| Phone/email | clear chỉ khi synthetic scenario cần | normalized + HMAC; clear allowlisted restricted | token/crosswalk isolated | suppressed/masked; không metric key |
| Customer source ID | namespaced | namespaced | enterprise crosswalk | opaque customer SK |
| FaceID/template/image | ngoài analytical scope | không propagate | only minimized match result if approved | no direct biometric reference |
| Employee ID/contact | restricted | token/namespaced | employee SK/history secure | opaque SK + permitted org attributes |
| Voucher/card redeemable code | restricted/tokenized | token | entitlement key | masked/token only |
| Payment/cost details | encrypted/restricted | minimized | finance secure facts | aggregated/role-secured |

## 3. HMAC/key rules

Use keyed HMAC with versioned secret in secret manager; no secret/salt in Git/log. Domain-separated context prevents cross-purpose linkability. Rotation supports dual-token transition and lineage; destroying key may be a deletion technique only when approved and impact understood.

## 4. Deterministic synthetic identifiers

Generator may create deterministic fake phone/email for reproducibility, nhưng chúng vẫn bị masking/tokenization control. Không dùng pattern/seed derived từ real row. Test asserts generated values/provenance and absence of reference file dependency.

## 5. BI and export

Mask at secure view/engine before BI. Superset/Power BI cannot unmask via calculated column, SQL access, export or cache. Low-count/customer drill-through follows purpose/RLS; direct contact action should route to approved operational system, not expose raw data in dashboard.

## 6. Validation

Schema-aware scan published columns/artifacts/logs; negative access; token stability within version; token separation across purposes; rotation; export/cache inspection; no credential/phone/email/biometric pattern in test failure output.

