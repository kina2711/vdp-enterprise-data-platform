# Sơ đồ kiến trúc triển khai

**Mã:** VDP-P2-DIA-DEP-001  
**Mục đích:** Phân biệt local development, CI và production-reference; không biến Docker Compose thành tuyên bố HA.

## 1. Ba môi trường logic

```mermaid
flowchart TB
    DEVUSER["Developer"] --> DEV
    GIT["Source repository"] --> CI
    GIT --> PROD

    subgraph DEV["Local Development — một máy"]
      D1["Core profile\nsource + storage + transform + BI"]
      D2["CDC profile — optional"]
      D3["Governance/observability profile — optional"]
      DV["Local persistent volumes\nsynthetic only"]
      D1 --- DV
      D2 --- DV
      D3 --- DV
    end

    subgraph CI["CI — ephemeral và isolated"]
      C1["Lint / unit / contract / secret scan"]
      C2["Synthetic integration environment"]
      C3["dbt/model/DQ/reconciliation tests"]
      C4["Build signed/versioned artifacts"]
      C1 --> C2 --> C3 --> C4
    end

    subgraph PROD["Production-reference — logical, chưa chọn runtime"]
      EDGE["Ingress/API boundary"]
      ING["Ingestion workloads"]
      STATE["Stateful data services"]
      TRANS["Transformation/query workloads"]
      BI["BI/semantic serving"]
      CTRL["Control plane"]
      OBS["Security/observability/catalog"]
      BAK["Independent backup/restore location"]
      EDGE --> ING --> STATE --> TRANS --> BI
      CTRL -.-> ING
      CTRL -.-> TRANS
      OBS -.-> STATE
      OBS -.-> BI
      STATE --> BAK
    end

    C4 -->|promote immutable version| PROD
```

## 2. Local profile

| Profile | Bắt buộc | Mục tiêu | Resource posture |
|---|---|---|---|
| `core` | Có | Synthetic source, minimum storage/query/transform, Superset | Chạy được happy path trên laptop |
| `cdc` | Tùy test | Change capture/event path | Chỉ bật khi phát triển CDC/replay |
| `power-bi` | Tùy ADR | External desktop/service integration | Không chứa PBIX/cache/credential không kiểm soát |
| `governance` | Tùy milestone | Catalog/DQ control POC | Bật sau khi có asset/owner/remediation |
| `observability` | Tùy milestone | Metrics/log/alert integration | Có resource budget và retention nhỏ |
| `scale-test` | Thủ công | Benchmark profile | Không chạy mặc định; synthetic-only |

## 3. Production-reference topology

Phase 2 yêu cầu logical isolation, không chọn Kubernetes/cloud/VM:

- private data subnet/segment cho stateful service;
- ingress riêng cho UI/API, không expose database raw;
- workload identity thay shared credential;
- encryption in transit/at rest;
- stateful volume có snapshot/backup độc lập;
- orchestrator/control database tách analytical workload;
- BI query/concurrency tách batch transformation;
- centralized audit và alert routing;
- immutable artifact promotion dev→test→prod;
- restore location/failure domain độc lập.

## 4. Network/trust boundary

```mermaid
flowchart LR
    Internet["External API/User"] -->|TLS + auth| Edge["TB-1 Edge"]
    Edge -->|allowlisted| App["TB-2 Workload zone"]
    App -->|workload identity| Data["TB-3 Restricted data zone"]
    Data -->|governed dataset| BI["TB-4 Consumption zone"]
    Admin["Privileged operator"] -->|MFA/JIT/audit| Ctrl["TB-5 Control zone"]
    Ctrl --> App
    Ctrl --> Data
    Data -->|encrypted backup| DR["TB-6 Recovery zone"]
```

## 5. Promotion và rollback

1. Source commit tạo immutable artifact/version.
2. CI chạy security/contract/integration/reconciliation.
3. Artifact được ký/checksum và promote; không build lại ở prod.
4. Schema change chạy compatibility gate và expand/contract khi cần.
5. Data model publish theo version/pointer; giữ last-known-good.
6. Rollback code không được phá backward-compatible data contract.
7. Restore data và replay event là procedure riêng, có test.

## 6. Claim boundary

Production-reference chỉ chứng minh thiết kế có xét HA/security/recovery. Chỉ được tuyên bố production-ready khi Phase 7/implementation có runtime evidence, load test, security review và restore drill; sơ đồ này tự nó không phải bằng chứng production.

