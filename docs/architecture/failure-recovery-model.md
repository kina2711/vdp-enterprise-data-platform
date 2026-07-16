# Mô hình failure, replay và recovery

**Mã tài liệu:** VDP-P2-REL-001  
**Phiên bản:** 1.0  
**Trạng thái:** Đề xuất — giá trị RPO/RTO chờ phê duyệt tại G2

## 1. Nguyên tắc

- Retry không được làm thay đổi logical outcome.
- Recovery không chỉ là restart job; phải biết offset/checkpoint, published version và control total.
- Raw/replay boundary độc lập với curated publication.
- Không delete/truncate last-known-good trước khi candidate version đạt.
- Code rollback, data rollback, replay và restore là bốn thao tác khác nhau.
- Backup chỉ có giá trị khi restore drill thành công.

## 2. Trạng thái một lần chạy

```mermaid
stateDiagram-v2
    [*] --> Registered
    Registered --> Running
    Running --> Quarantined: contract/schema lỗi
    Running --> Failed: technical failure
    Running --> Validating
    Validating --> FailedQuality: DQ/reconciliation fail
    Validating --> PublishReady: đạt control
    PublishReady --> Published
    Published --> Superseded: version mới publish
    Failed --> Retrying
    Retrying --> Running
    FailedQuality --> Correcting
    Correcting --> Running
    Quarantined --> Correcting
    Published --> [*]
```

## 3. Failure-mode matrix

| ID | Failure | Detection | Containment | Recovery | Không được làm |
|---|---|---|---|---|---|
| FM-001 | Source unavailable | Connection/heartbeat/freshness | Không advance watermark | Retry/backoff; resume checkpoint | Full reload không bounded |
| FM-002 | Source schema breaking | Contract compatibility | Quarantine new version | Approve adapter/schema expand-contract | Positional insert hoặc `SELECT *` |
| FM-003 | CDC connector/broker stop | Lag/heartbeat/offset | Giữ last committed offset | Restart và resume; bounded replay | Reset offset tùy tiện |
| FM-004 | Duplicate/out-of-order | Key/version/order rule | Giữ raw; quarantine conflict nếu cần | Idempotent projection và event-time reorder | Drop raw duplicate không audit |
| FM-005 | Delete/tombstone sai | Reconciliation/state test | Chặn publish projection | Replay từ raw với rule version sửa | Hard delete canonical history không policy |
| FM-006 | API page/cursor thiếu | Page/control total/completeness | Candidate run không publish | Resume cursor hoặc bounded backfill | Coi HTTP 200 là complete |
| FM-007 | File lỗi/trùng | Manifest/checksum/schema | Quarantine file | Sửa/reissue version; replay manifest | Chọn “latest” không version/checksum |
| FM-008 | Transformation code lỗi | Task/model test | Candidate table/version riêng | Fix code rồi rerun deterministic interval | Truncate last-known-good |
| FM-009 | DQ/reconciliation fail | Rule/control total | Block publication | Root cause, correct source/rule, replay | Nới tolerance không owner |
| FM-010 | Identity collision | Match/confidence/uniqueness | Exception queue; không auto-merge | Steward resolve, versioned merge/unmerge | Dedupe chỉ bằng phone |
| FM-011 | Semantic/BI refresh fail | Dataset freshness/query health | Giữ published version trước | Refresh/repoint/rollback artifact | Hiển thị data stale không freshness |
| FM-012 | Reverse delivery fail | Delivery status/ack/lag | Không ảnh hưởng canonical mart | Retry/backoff/DLQ/manual replay | Resend toàn history không idempotency |
| FM-013 | Credential compromise | Secret scan/audit/anomaly | Revoke, isolate workload | Rotate, rebuild artifact, audit scope | Chỉ xóa value khỏi HEAD |
| FM-014 | Stateful storage loss | Health/checksum/replication | Stop writes/publish | Restore backup rồi replay delta | Tuyên bố recovery khi chưa verify |
| FM-015 | Region/host failure | SLO/infra alert | Fail closed hoặc degraded read | Recovery order theo dependency | Start BI trước data/control state |

## 4. Recovery order

```mermaid
flowchart LR
    A["1. Identity, secret, network, DNS"] --> B["2. Metadata/control databases"]
    B --> C["3. Raw/stateful analytical storage"]
    C --> D["4. Event/checkpoint/ingestion services"]
    D --> E["5. Transformation và reconciliation"]
    E --> F["6. Semantic/query serving"]
    F --> G["7. BI và reverse delivery"]
    G --> H["8. End-to-end validation và reopen"]
```

Không reopen consumer chỉ vì service process chạy. Phải kiểm tra checksum, offset/watermark, freshness, control total và security policy.

## 5. Replay model

### 5.1 Event replay

- Chọn source/stream/partition và offset/time range.
- Gắn `replay_id`, reason, requester, approval và target sandbox/candidate version.
- Consumer dùng idempotency/version rule.
- So sánh control total với original/current expectation.
- Chỉ promote sau validation.

### 5.2 Batch backfill

- Dùng explicit `[interval_start, interval_end)` và as-of date.
- Không dùng `CURRENT_DATE` bên trong transformation.
- Freeze code/contract version.
- Chunk có manifest và status.
- Late correction sau closed period cần finance/business approval.

### 5.3 Model rebuild

- Rebuild vào relation/version riêng.
- Test key, relationship, row/control total, metric variance.
- Atomic switch/pointer.
- Giữ previous version theo rollback window.

## 6. Backup scope

| Asset | Backup | Restore test | Replay bổ sung |
|---|---|---|---|
| Source synthetic schema/config | Versioned code + DB backup | Dựng lại seed và state checkpoint | Mutation log/CDC scenario |
| Raw landing | Immutable copy/version + metadata | Sample/full checksum restore | Nguồn hoặc event replay nếu retention cho phép |
| Analytical store | Snapshot/backup theo engine | Restore model + control total | Rebuild từ raw cho derived layer |
| Orchestrator/control DB | Consistent backup | DAG/run/connection metadata restore | Không thay thế raw replay |
| Contract/catalog metadata | Repository + metadata backup | Re-link owner/lineage/version | Re-scan asset sau restore |
| BI/semantic artifacts | Source-controlled artifact + export | Deploy sạch và parity test | Refresh từ mart |
| Secrets | Provider-native protected backup/escrow | Break-glass recovery test | Rotate sau recovery khi cần |

## 7. RPO/RTO đề xuất theo service class

| Class | Ví dụ | RPO đề xuất | RTO đề xuất | Ghi chú |
|---|---|---:|---:|---|
| OP-1 | Booking selected events và exception mart | ≤15 phút | ≤4 giờ | Cần CDC/checkpoint hoặc incremental tương đương |
| OP-2 | Inventory/customer/sales operational | ≤2 giờ | ≤8 giờ | Batch incremental có thể đủ |
| AN-1 | Daily finance/loyalty/marketing/executive | ≤24 giờ | ≤24 giờ | Closed-period/reconciliation ưu tiên hơn latency |
| DEV | Local portfolio environment | Có thể tái sinh | ≤1 ngày làm việc | Synthetic source và code là recovery path chính |

Các giá trị này là `proposed`, không phải SLA production đã chứng minh.

## 8. Degraded mode

- Ingestion down: BI đọc last-known-good, hiển thị freshness/staleness.
- Semantic service down: direct governed mart query chỉ nếu emergency path đã thiết kế và audit.
- Catalog down: pipeline có thể tiếp tục trong grace period nếu contract cache an toàn; không deploy breaking change.
- DQ engine down: critical mart không publish nếu critical control không chạy.
- Reverse delivery down: queue/DLQ giữ event; analytical serving không rollback.

## 9. Recovery acceptance evidence

- Failure injection cho connector, storage, API, transformation và BI.
- Restart không mất/nhân logical record.
- Restore checksum/control total đạt.
- Replay deterministic theo code/contract version.
- RPO/RTO đo bằng timestamp, không tự khai báo.
- Runbook có owner, command, prerequisite, rollback và validation.
- Incident record có impact/decision và postmortem action.

