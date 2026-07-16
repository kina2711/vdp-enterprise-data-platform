# Quản lý Thay đổi, Phiên bản và Ngoại lệ

## 1. Versioning

- Contract/schema/metric/policy dùng Semantic Versioning theo semantic impact.
- `MAJOR`: breaking grain/key/type/meaning/unit/time/access.
- `MINOR`: backward-compatible field/metric capability.
- `PATCH`: documentation/test/bug fix không đổi contract; nếu restate history thì vẫn là material correction record.
- Rule/policy luôn có `effective_from`, approver và supersedes relation.

## 2. Change classes

| Class | Ví dụ | Gate |
|---|---|---|
| Standard | description/test bổ sung | technical review + CI |
| Material compatible | optional column, quality threshold chặt hơn | owner/steward + consumer tests |
| Breaking | grain/key/meaning/remove/role date | owner + architect + consumers + migration |
| Critical | identity matching, cash-in/refund, access/retention | governance/security/domain authority + evidence |
| Emergency | contain leakage/corruption | execute minimal containment, retrospective approval/PIR |

## 3. Change workflow

Request → classify → impacted assets/consumers/CDE/metrics → proposal/ADR if needed → contract diff → approvals → dual run/backfill → reconciliation/UAT → release → monitor → close/deprecate.

Mọi change request có reason, owner, planned effective time, compatibility, impact, test/evidence, rollback, communication và expiry nếu temporary.

## 4. Exception/waiver record

| Field | Bắt buộc |
|---|---|
| Exception ID/control | Có |
| Business reason và risk | Có |
| Scope/asset/environment | Có |
| Compensating control | Có |
| Owner + approving authority | Có |
| Start/expiry | Có; không indefinite |
| Detection/monitoring | Có |
| Remediation plan/date | Có |
| Closure evidence | Có |

Exception không dùng để bỏ qua synthetic-only, secret leakage hoặc unauthorized restricted access. Critical DQ waiver phải làm metric/data product hiển thị qualified status.

## 5. Contract diff controls

CI so sánh schema fields/types/nullability, grain/key/time metadata, classification/CDE, SLO, quality rules, retention/access và downstream exposures. Text description đổi không được che semantic change; reviewer xác nhận reason code.

## 6. Business rule change

Cash-in, refund, tier/churn, attribution, COGS/allocation hoặc time cutoff thay đổi cần rule version, effective date, impacted period, restatement choice và before/after metric comparison. Không rewrite toàn history mà thiếu recorded-time evidence.

## 7. Emergency change

Containment có thể đi trước approval khi P0; phải giới hạn blast radius, log actor/action, preserve evidence, có rollback và PIR trong thời gian đã định. Emergency không trở thành đường tắt thường xuyên.

