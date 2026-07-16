# ADR-010 — Deployment và infrastructure boundary

- **Ngày:** 16/07/2026
- **Status:** Accepted — G3, 16/07/2026
- **Owner:** Solution Architect / DataOps
- **Review:** Khi production environment/budget được xác nhận

## Decision

Docker Compose với profiles là local development/integration baseline. CI chạy lint/unit/contract và bounded integration profiles. Production-reference giữ platform-neutral; chưa chọn Kubernetes/Terraform/cloud provider.

## Rationale

Không có production environment, budget, HA topology hoặc team vận hành để biện minh Kubernetes. Compose cho reproducibility nhưng không tạo HA.

## Mandatory controls

Pinned versions/digests, health/readiness checks, resource limits, non-root khi hỗ trợ, isolated networks, persistent volumes, secrets ngoài repo, SBOM/vulnerability scan, backup/restore runbook, explicit reset command và clean-machine test.

## Production trigger

Chọn Kubernetes/managed container/IaC khi có environment authority và ít nhất một nhu cầu: multi-node HA, autoscaling, workload isolation, rolling release, policy enforcement hoặc managed service integration. Khi đó lập ADR topology, IAM/network, secrets, DR, FinOps và Terraform/Pulumi.

## Consequence

Portfolio chỉ được tuyên bố “production-ready design/control evidence”, không được nói local Compose là production deployment.
