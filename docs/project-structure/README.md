# Phase 4 — Thiết kế cấu trúc project

**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt tại G4 ngày 16/07/2026 — chưa scaffold runtime  
**Phạm vi:** Monorepo `vdp-data-pipeline`, chỉ dành cho VDP greenfield synthetic-only  
**Owner:** Project Owner / Principal Data Architect

## 1. Mục tiêu

Thiết kế một repository contract đủ rõ để một contributor hoặc AI khác có thể:

- đặt code đúng module và đúng ownership;
- không đưa business logic vào Airflow hoặc BI;
- không vô tình sử dụng dữ liệu thật;
- chạy cùng một task interface ở local và CI;
- phân biệt source code, configuration, generated artifact và runtime state;
- bật/tắt công nghệ theo profile mà không làm core repository phụ thuộc mọi optional service;
- truy từ requirement/contract/model/test/dashboard/runbook về đúng artifact.

Phase 4 chỉ thiết kế cấu trúc và contract. Root `README.md`, `pyproject.toml`, Compose, DAG, dbt project và source package vẫn là planned files cho scaffold sau G4. README cuối cùng của toàn dự án chỉ được hoàn thiện ở release phase và phải định vị đây là hệ thống greenfield tự xây mới, không phải migration/rebuild hệ thống tham chiếu.

## 2. Bộ tài liệu

| File | Vai trò |
|---|---|
| [repository-principles.md](repository-principles.md) | Nguyên tắc modularity, dependency direction và repository invariants |
| [planned-repository-tree.md](planned-repository-tree.md) | Cây thư mục mục tiêu đầy đủ và giải thích từng nhánh |
| [module-contracts.md](module-contracts.md) | Public interface, owner, allowed/forbidden dependency từng module |
| [file-manifest.csv](file-manifest.csv) | Planned file-level register: path, milestone, owner, purpose và acceptance |
| [configuration-and-secrets.md](configuration-and-secrets.md) | Config hierarchy, secrets, environment và runtime state |
| [dependency-and-versioning.md](dependency-and-versioning.md) | Python/container/dbt/schema/version compatibility policy |
| [ci-entrypoints-and-test-taxonomy.md](ci-entrypoints-and-test-taxonomy.md) | Task interface, CI workflow, test pyramid và change-based gates |
| [developer-workflow.md](developer-workflow.md) | Clean checkout, branch/PR, up/down/reset và evidence workflow |
| [ownership-and-change-control.md](ownership-and-change-control.md) | CODEOWNERS design, RACI và cross-module change protocol |
| [generated-artifact-policy.md](generated-artifact-policy.md) | Commit/ignore/retention policy cho data, logs, BI, dbt và evidence |
| [phase-4-traceability.csv](phase-4-traceability.csv) | ADR/NFR/risk → folder/file/control |
| [phase-4-quality-gate.md](phase-4-quality-gate.md) | Cổng G4 trước khi scaffold implementation |

## 3. Quyết định tóm tắt

- Dùng monorepo để giữ atomic change giữa contract → ingestion → dbt → semantic → BI → test.
- Tổ chức top-level theo capability/ownership, không theo source brand cũ hoặc tên DAG cũ.
- Python packages dùng `src/` layout; Airflow DAG chỉ import package/public CLI, không chứa transform.
- dbt là boundary cho analytical transformation; semantic definitions nằm ngoài dashboard.
- Infrastructure tách khỏi application configuration; Compose dùng overlays/profiles.
- Không tạo active Terraform/Kubernetes module trước khi production environment ADR được duyệt.
- Không commit runtime data, object-store volume, Kafka log, dbt target, Superset DB hoặc Power BI cache.

## 4. Trạng thái chuyển tiếp

G4 đã được phê duyệt. Repository foundation chỉ được scaffold theo milestone và manifest; không tạo hàng loạt empty folder, không tự ý pin dependency hoặc triển khai runtime ngoài phase thực thi đã được cho phép.
