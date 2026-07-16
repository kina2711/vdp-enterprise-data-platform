# Kiến trúc security và trust boundary

**Mã tài liệu:** VDP-P2-SEC-001  
**Phiên bản:** 1.0  
**Trạng thái:** Đề xuất — chờ review G2  
**Phạm vi:** Synthetic runtime vẫn phải mô phỏng enterprise security control; không vì dữ liệu giả mà bỏ control.

## 1. Mục tiêu bảo vệ

1. Không để real data hoặc legacy credential đi vào target platform.
2. Bảo vệ synthetic PII/HR/biometric/finance như dữ liệu nhạy cảm để kiểm thử control thật.
3. Tách quyền producer, transformer, steward, analyst, BI viewer, operator và admin.
4. Ngăn raw/restricted data bị truy cập trực tiếp từ BI.
5. Mọi privileged action, schema change, export và reverse delivery có audit.
6. Secret không nằm trong code, image, Compose, log, notebook hoặc report.

## 2. Trust boundary

```mermaid
flowchart TB
    U["User / external API / file producer"] --> TB1["TB-1 External ingress"]
    TB1 --> ING["Ingestion workloads"]
    ING --> TB2["TB-2 Restricted raw data"]
    TB2 --> TRANS["Standardization / integration workloads"]
    TRANS --> TB3["TB-3 Core restricted data"]
    TB3 --> MART["Curated / semantic publication"]
    MART --> TB4["TB-4 Consumption"]
    TB4 --> BI["Superset / Power BI / analyst"]
    MART --> TB5["TB-5 Reverse delivery"]
    TB5 --> EXT["Contracted operational consumer"]
    ADM["Admin / CI / orchestrator"] --> TB6["TB-6 Privileged control plane"]
    TB6 --> ING
    TB6 --> TRANS
    TB6 --> MART
    TB2 --> TB7["TB-7 Backup / recovery"]
    TB3 --> TB7
```

## 3. Classification model

| Class | Ví dụ synthetic VDP | Quyền mặc định | Serving policy |
|---|---|---|---|
| Public | README, architecture docs, non-sensitive aggregate demo | Public/repository | Không chứa identifier/secret/internal endpoint |
| Internal | Product/category, non-sensitive operational metadata | Authenticated internal | Aggregate/detail theo role |
| Confidential | Booking, sales, inventory, campaign performance | Named workload/persona | Row-level policy, export audit |
| Restricted PII | Customer/phone/contact/identity crosswalk | Identity service, steward có purpose | Token/mask; BI chỉ thấy khi use case duyệt |
| Restricted HR | Employee, contract, attendance, allocation | HR/authorized manager | RLS/CLS, retention, audit |
| Restricted Finance | Payment, cash-in, receivable, cost/margin | Finance persona/workload | Reconciliation, segregation of duties |
| Restricted Biometric | FaceID/check-in reference | Chỉ matching service được duyệt | Không expose raw template/image; synthetic event ID ưu tiên |
| Secret | Password/token/key/certificate | Secret manager/workload identity | Không query/publish/log |

## 4. Persona và quyền

| Persona | Đọc | Ghi/thực thi | Bị cấm |
|---|---|---|---|
| Source simulator | Synthetic OLTP schema của chính nó | Sinh/mutate synthetic transaction | Analytical store, BI admin, legacy dataset |
| Ingestion workload | Source contract được cấp | Raw landing, checkpoint/run ledger | Curated metric, user administration |
| Transformation workload | Raw/standardized theo dependency | Standardized/core/mart candidate version | Publish nếu reconciliation fail |
| Data steward | Masked profiles, identity exception | Approve/resolve crosswalk theo workflow | Raw secret/biometric payload |
| Analyst/AE | Standardized/core/mart theo purpose | Model code/test; không sửa source | Restricted clear identifier nếu không cần |
| BI viewer | Governed semantic dataset | Filter/drill/action theo role | Raw/staging/direct database admin |
| Finance/HR privileged viewer | Domain mart theo role | Approve metric/control total | Cross-domain unrestricted export |
| DataOps operator | Health/run/metric/log đã redact | Deploy/restart/restore theo runbook | Xem business payload mặc định |
| Platform admin | Control-plane metadata | JIT privileged operation | Shared permanent admin credential |
| CI workload | Source code và synthetic fixture | Build/test/sign artifact | Production secret hoặc real dataset |

## 5. Authentication và authorization

- Human identity: SSO/MFA khi environment hỗ trợ; local dùng account tách biệt và không hard-code.
- Workload identity: service account riêng theo component; short-lived token/certificate khi khả thi.
- Authorization: deny-by-default, least privilege, separation of duties.
- Data access: role + domain + classification + purpose; RLS/CLS/masking ở serving boundary.
- Privileged access: just-in-time, time-bound, ticket/approval và audit.
- Break-glass: credential riêng, sealed/monitored, auto-expire và post-incident review.

## 6. Secret architecture

```text
Developer/CI/Runtime identity
→ approved secret provider
→ short-lived or scoped credential
→ service connection
```

Control bắt buộc:

- `.env.example` chỉ liệt kê tên biến, không chứa value thật;
- secret scan pre-commit và CI;
- không log DSN/header/token;
- rotation/revocation procedure;
- credential theo environment, không dùng chung;
- inventory owner/expiry/last-rotated;
- image/config artifact không chứa secret layer.

## 7. Encryption và network

- TLS cho external, service-to-service và database connection khi runtime hỗ trợ.
- Encryption at rest cho stateful volume, backup và artifact nhạy cảm.
- Private network cho database/raw/control plane; BI không expose raw database.
- Egress allowlist cho API adapter; DNS/service name thay hard-coded IP.
- Backup key/credential tách production credential.
- Log/metric label không chứa PII hoặc high-cardinality direct identifier.

## 8. Privacy và identity-resolution control

- Phone/contact không là enterprise unique key.
- Crosswalk tách source ID khỏi enterprise surrogate.
- Match rule có version, evidence và confidence.
- False merge/split có exception queue và merge/unmerge audit.
- Mask/token stable chỉ khi use case cần join; không dùng hash yếu như anonymization claim.
- Purpose, retention và consumer cho identity/profile phải rõ.
- Deletion/expiry được propagate tới projection/serving theo contract; raw audit retention có policy riêng.

## 9. BI security

- BI chỉ đọc semantic/curated dataset đã publish.
- Superset role/dataset permission và Power BI RLS/OLS phải ánh xạ cùng policy intent.
- Export/download bị giới hạn theo classification.
- Cache chứa restricted data phải có isolation/expiry.
- Dashboard URL/filter không lộ direct identifier.
- Metric parity test đi kèm security-behavior parity khi dual BI.

## 10. Audit event tối thiểu

| Audit event | Thuộc tính |
|---|---|
| Authentication/admin | actor/workload, action, target, timestamp, result, correlation ID |
| Data access/export | persona, asset, classification, purpose, row scope, result |
| Contract/schema change | version cũ/mới, compatibility, approver, deployment |
| Pipeline/replay/backfill | run ID, interval/offset, actor, reason, affected asset |
| Identity merge/unmerge | source IDs, enterprise ID, rule/evidence version, steward |
| Metric publication | metric/version, owner, test/reconciliation result |
| Reverse delivery | delivery ID, target, payload version, status/ack/retry |
| Backup/restore | backup ID, scope, checksum, operator, restore evidence |

## 11. Threats và mitigation

| Threat | Attack/failure path | Control chính | Residual risk |
|---|---|---|---|
| Secret commit | DAG/Compose/notebook chứa credential | Scan, managed secret, rotation | History cần purge/rotate |
| Unauthorized raw access | BI/user connect raw database | Network isolation, deny, separate identities | Admin misuse → audit/JIT |
| PII leakage in logs | Payload/error dump | Structured redact, schema-aware logging | Custom library có thể bỏ sót |
| False identity merge | Phone reuse/typo | Multi-signal rule, confidence, exception queue | Manual review cost |
| Malicious/bad file | Schema/payload injection | Manifest, allowlist, quarantine, parser limit | Unknown format zero-day |
| Supply-chain image | Unpinned/vulnerable dependency | Pin, SBOM/scan/sign | Patch lag |
| Over-privileged service | Shared DB account | Per-workload role, least privilege | Operational complexity |
| BI data exfiltration | Export restricted detail | RLS/CLS, export policy, audit | Screenshot cannot be fully prevented |

## 12. Security acceptance criteria G2

- Trust boundary và classification rõ.
- Mỗi component có workload/persona owner.
- Không raw-to-BI path.
- Secret/data boundary và greenfield positioning được giữ.
- Identity, HR, finance và biometric control có design.
- Audit/recovery/reverse delivery event được nêu.
- Product implementation chi tiết được chuyển sang Phase 3/6/7, không giả vờ đã chạy.

