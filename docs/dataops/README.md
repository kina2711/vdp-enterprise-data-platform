# Phase 7 — DataOps

**Mã bộ tài liệu:** VDP-P07-DOPS  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt tại G7 ngày 16/07/2026  
**Phạm vi:** VDP greenfield, synthetic-only  
**Owner:** DataOps/SRE role; Principal Architect accountable cho architecture alignment

## 1. Kết quả Phase 7

Phase 7 định nghĩa operating system cho nền tảng:

`code/config/contract → CI gates → immutable artifact → environment promotion → runtime health/data publish → observe/alert/respond → backup/restore/replay → evidence`

Mục tiêu là một người có thể vận hành baseline 15–20 giờ/tuần, nhưng vẫn mô phỏng đúng separation of duties, recovery và security của enterprise. Không chạy tất cả dịch vụ mọi lúc và không gọi một-node Docker Compose là HA/production.

## 2. Ba mức bằng chứng

- **Designed:** policy/topology/runbook trong Phase 7.
- **Implemented:** config/code/runtime đã tồn tại và test.
- **Proven:** load/failure/restore/security drill cho kết quả đạt trên environment được mô tả.

G7 chỉ phê duyệt mức Designed. Các claim production-ready cần mức Proven ở implementation/release.

Bộ thiết kế gồm 29 artifacts: 16 CI pipeline definitions, 10 SLOs, 18 actionable alerts, 15 backup records, 16 DR scenarios, 20 service-operation records và 46 traceability controls.

## 3. Bộ tài liệu

| File | Vai trò |
|---|---|
| [dataops-principles-and-operating-model.md](dataops-principles-and-operating-model.md) | Invariants, responsibilities và service ownership |
| [environment-strategy.md](environment-strategy.md) | Local, CI, test/reference và production-reference boundaries |
| [compose-profile-design.md](compose-profile-design.md) | Core/CDC/BI/observability/governance/scale profiles và dependency order |
| [container-image-standard.md](container-image-standard.md) | Image pinning, build, user, SBOM, scanning và lifecycle |
| [configuration-and-secrets-runtime.md](configuration-and-secrets-runtime.md) | Config precedence, secrets, rotation và break-glass |
| [network-and-runtime-security.md](network-and-runtime-security.md) | Network zones, ports, TLS/auth, runtime hardening |
| [ci-cd-strategy.md](ci-cd-strategy.md) | PR/main/release workflows và promotion/rollback |
| [ci-pipeline-matrix.csv](ci-pipeline-matrix.csv) | Trigger, jobs, inputs, evidence, blocking status |
| [test-strategy-and-quality-gates.md](test-strategy-and-quality-gates.md) | Test pyramid, change-impact, flaky/quarantine policy |
| [release-promotion-and-rollback.md](release-promotion-and-rollback.md) | Versioning, migration, LKG, rollback và data restatement |
| [artifact-sbom-and-provenance.md](artifact-sbom-and-provenance.md) | Artifact manifest, signing/checksum/SBOM/provenance |
| [observability-architecture.md](observability-architecture.md) | Infra/pipeline/data/lineage/security/BI telemetry |
| [slo-catalog.yaml](slo-catalog.yaml) | SLI/SLO/error-budget catalog theo service class |
| [alert-catalog.yaml](alert-catalog.yaml) | Alert severity, expression intent, owner, runbook, suppression |
| [logging-standard.md](logging-standard.md) | Structured logging, correlation, redaction và retention |
| [alert-routing-and-oncall.md](alert-routing-and-oncall.md) | Routing, escalation, dedup, maintenance và solo mode |
| [incident-management-runbook.md](incident-management-runbook.md) | Incident lifecycle, command, communication, PIR |
| [backup-strategy.md](backup-strategy.md) | Backup scope/type/encryption/immutability/verification |
| [backup-inventory.yaml](backup-inventory.yaml) | Machine-readable backup/rebuild inventory |
| [restore-and-replay-runbook.md](restore-and-replay-runbook.md) | Dependency restore order, replay, reconciliation |
| [disaster-recovery-strategy.md](disaster-recovery-strategy.md) | DR tiers, failure domains, RPO/RTO và exercises |
| [dr-scenario-matrix.csv](dr-scenario-matrix.csv) | Scenarios, detection, recovery, data loss, evidence |
| [capacity-performance-and-cost.md](capacity-performance-and-cost.md) | Resource budget, performance profiles, scaling/cost triggers |
| [maintenance-and-housekeeping.md](maintenance-and-housekeeping.md) | Iceberg/Kafka/DB/Airflow/BI/monitoring maintenance |
| [service-operations-matrix.csv](service-operations-matrix.csv) | Service owner/state/health/backup/recovery/dependency |
| [dataops-raci.md](dataops-raci.md) | RACI, separation và operating cadence |
| [dataops-requirements-traceability.csv](dataops-requirements-traceability.csv) | NFR/risk/gate → DataOps control/evidence |
| [phase-7-quality-gate.md](phase-7-quality-gate.md) | G7 và D7 cần phê duyệt |

## 4. Technology posture

- Docker Compose là local integration/runtime baseline.
- GitHub Actions là CI/CD baseline nhưng workflow thực tế chỉ được scaffold ở milestone implementation.
- Prometheus + Grafana là monitoring baseline; structured stdout là logging baseline; Loki deferred.
- Kubernetes/Terraform/cloud HA không được scaffold khi deployment authority chưa có.
- Superset là BI core; Power BI là optional external consumer profile.
- Kafka/Connect/Apicurio chỉ bật trong `cdc` profile cho selected events.

## 5. Ranh giới

Không dùng dữ liệu thật, không lưu secret, không commit runtime volume/dump/cache, không hard-code production sizing/cost/retention khi NFR/authority còn mở.

## 6. Trạng thái chuyển tiếp

G7 đã được phê duyệt. Phase 8 được phép formalize Business Analysis và traceability; DataOps controls vẫn cần runtime implementation/drill trước khi mang nhãn `Implemented` hoặc `Proven`.
