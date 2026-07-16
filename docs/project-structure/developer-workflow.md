# Developer workflow contract

## 1. Clean checkout flow mục tiêu

```mermaid
flowchart LR
    C["Clone"] --> V["task doctor"]
    V --> S["task setup"]
    S --> Q["task validate"]
    Q --> U["task up PROFILE=core"]
    U --> G["task generate SCENARIO=valid_baseline SEED=..."]
    G --> T["task test:core"]
    T --> D["Open Superset only when bi profile requested"]
```

Root README draft chỉ được scaffold sau G4; final README hoàn thiện ở release phase và tuân DEC-POS-001.

## 2. Branch và PR

- Branch ngắn theo capability/vertical slice; không một PR vừa nâng Kafka major vừa đổi KPI.
- PR template yêu cầu: objective, affected contracts, data/security impact, test evidence, rollback, docs/ADR, synthetic-only assertion.
- Commit không chứa generated data/log/cache/secret.
- Breaking contract change phải có consumer inventory/deprecation plan.

## 3. Local lifecycle

### Up

`task up PROFILE=core` resolve base + overlay, validate config, start dependency order, wait readiness và bootstrap idempotent. Không tự generate data nếu user chưa yêu cầu scenario.

### Down

`task down` dừng services nhưng giữ volumes. Teardown không xóa evidence hoặc state bất ngờ.

### Reset

`task reset` là destructive action riêng:

1. resolve absolute project root;
2. liệt kê đúng named volumes/bind paths thuộc project;
3. từ chối path ngoài project/runtime area;
4. yêu cầu explicit flag trong non-interactive CI;
5. xóa và ghi audit summary.

### Rebuild

Image rebuild dùng locked versions/digest; cache invalidation rõ. Không curl/download plugin vào running container.

## 4. Feature change workflow

1. Update requirement/contract/ADR nếu cần.
2. Viết failing unit/contract test.
3. Implement module public interface.
4. Chạy affected tests theo impact matrix.
5. Tạo redacted evidence summary.
6. Update docs/lineage/runbook.
7. PR review theo CODEOWNERS.

## 5. Notebook workflow

Notebook chỉ dùng synthetic query hoặc curated synthetic dataset. Notebook phải:

- không chứa credential/output row dump;
- clear outputs trước commit trừ chart/schema summary đã review;
- chuyển reusable logic sang package/dbt;
- có purpose, seed, query/model version và limitation;
- không trở thành production pipeline.

## 6. Incident/change learning

Failure POC hoặc local incident ghi timeline, impact, root cause, remediation, prevention và link test. Không chỉ sửa config rồi bỏ qua evidence.

## 7. Definition of local done

Một change chỉ local-done khi format/lint/type/unit/contract phù hợp pass, documentation cập nhật, không secret/forbidden path, generated artifact sạch và command chạy lại deterministic.
