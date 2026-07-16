# Trình tự tạo file trong execution

## Nguyên tắc Just-in-Time Scaffold

Không tạo toàn bộ cây thư mục chỉ để “đẹp”. Một directory xuất hiện khi có ít nhất một executable artifact, contract hoặc README chỉ rõ owner/entrypoint. Generated/runtime state chỉ được tạo bởi task và nằm trong ignore policy.

## Stage 1 — Root control plane

Tạo theo thứ tự: `pyproject.toml` → `Taskfile.yml` → config schema/loader → `.env.example` → `.gitignore`/pre-commit → CI workflow → evidence schema. Verify: clean install, config negative test, deny-path/secret canary.

## Stage 2 — Local core platform

`infrastructure/compose/compose.yml` → core profile → network/volume config → readiness scripts → local runbook. Không thêm CDC/BI/observability profile trước khi core health và resource budget pass.

## Stage 3 — Contract trước generator

`contracts/source/synthetic-booking/v1.yaml` → MySQL DDL → generator entities/clock → CLI → lifecycle scenarios → fault/scale profiles → provenance tests. Không viết no-show/late-cancel logic trước BLK-001/002.

## Stage 4 — POC trước platform hóa

POC compatibility script/table bootstrap → report/ADR evidence → CDC Compose profile → registry policy → connector template → restart/schema tests. Nếu POC fail, cập nhật ADR trước khi tạo thêm production-shaped config.

## Stage 5 — Bronze rồi Silver

Bronze contract → sink config → envelope DQ → replay test → dbt project → staging event → ordered event → current-state model → Airflow DAG. DAG chỉ gọi tested commands; không chứa SQL business dài.

## Stage 6 — Booking product

Owner rule pack → fact/dim/bridge specs → dbt models/tests → reconciliation → metric contract → semantic model → dashboard export/RLS → UAT/sign-off. Power BI mapping chỉ tạo khi optional gate pass.

## Stage 7 — Conformed core

Identity policy/SOP → identity evidence/decision ledgers → conflict queue → customer dimension → product/branch/employee dimensions → conformance/privacy tests. Không tạo “golden customer” trước merge/unmerge evidence.

## Stage 8 — Domain expansions

- Customer/Loyalty: metric/rule contract → ledger/core mart → semantic/action.
- Finance/Inventory: authority/control totals → facts/ledgers → as-of/reconcile → metrics/dashboard.
- Marketing: API contract/mock → incremental ingestion → mapping/completeness → attribution/margin → dashboard/recommendation.

Mỗi branch chỉ tạo file khi domain DoR pass; nếu blocked, chỉ giữ discovery document và mock contract.

## Stage 9 — Controls cùng sản phẩm

Mỗi contract/model/DAG/dashboard bổ sung ngay: registry entry, owner/classification, tests, lineage, SLI/alert, runbook, access policy và evidence selector. Không dồn WP-080–085 tới cuối.

## Stage 10 — Release artifacts cuối cùng

Chỉ sau runtime proven: release verifier → full manifest/SBOM → clean-machine script → release notes → README → portfolio case study. README lấy version/component/status từ machine-readable registry để giảm drift.

## File lifecycle

`PROPOSED → DRAFT → REVIEWED → VALIDATED → CERTIFIED → DEPRECATED → RETIRED`. Xóa file published cần deprecation notice, consumer check và replacement/retirement evidence; không hard-delete history/contract version tùy tiện.
