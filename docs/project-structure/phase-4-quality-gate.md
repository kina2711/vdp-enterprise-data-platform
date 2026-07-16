# Cổng chất lượng Phase 4 — Project Structure

**Mã cổng:** G4  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** `ĐÃ ĐẠT — ĐƯỢC CHỦ DỰ ÁN PHÊ DUYỆT`  
**Ngày phê duyệt:** 16/07/2026  
**Bằng chứng phê duyệt:** Phản hồi `CONFIRM PHASE 4` của chủ dự án.  
**Điều kiện sang Phase 5:** Đã thỏa mãn. Có thể thiết kế Data Modeling Phase 5; việc scaffold/implementation vẫn tuân thủ manifest, milestone và quality gate tương ứng.

## 1. Gate checklist

| ID | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| G4-01 | G3 và 10 ADR đã Accepted | ĐẠT | G3 record và ADR index |
| G4-02 | Có complete planned tree cho mọi workstream | ĐẠT | `planned-repository-tree.md` |
| G4-03 | Top-level theo capability/ownership | ĐẠT | repository principles/module contracts |
| G4-04 | Dependency direction và forbidden dependency rõ | ĐẠT | Mermaid + contract matrix |
| G4-05 | File-level manifest có owner/purpose/milestone/acceptance | ĐẠT | `file-manifest.csv` |
| G4-06 | Config hierarchy/secrets/runtime state tách rõ | ĐẠT | `configuration-and-secrets.md` |
| G4-07 | Dependency/image/schema versioning và exit control rõ | ĐẠT | `dependency-and-versioning.md` |
| G4-08 | CI entry points và change-impact test matrix rõ | ĐẠT | `ci-entrypoints-and-test-taxonomy.md` |
| G4-09 | Developer up/down/reset an toàn | ĐẠT | `developer-workflow.md` |
| G4-10 | CODEOWNERS và cross-role approval rõ | ĐẠT | `ownership-and-change-control.md` |
| G4-11 | Generated data/cache/BI artifact policy rõ | ĐẠT | `generated-artifact-policy.md` |
| G4-12 | Synthetic-only/greenfield boundary có automated control | ĐẠT | PS-001/PS-002 |
| G4-13 | Optional tool không làm core phụ thuộc | ĐẠT | profile/tree/dependency policy |
| G4-14 | Không tạo Terraform/Kubernetes giả khi chưa có environment ADR | ĐẠT | tree disposition |
| G4-15 | Chủ dự án phê duyệt D4-001–D4-010 | ĐẠT | `CONFIRM PHASE 4`, ngày 16/07/2026 |

## 2. Quyết định cần phê duyệt

| ID | Decision | Tác động |
|---|---|---|
| D4-001 | Dùng modular monorepo | Atomic contract→pipeline→model→BI change; cần dependency guard |
| D4-002 | Top-level theo capability, không theo brand/source/DAG cũ | Tránh tái tạo silo Menard/Chando/F3 và staging mixed-layer |
| D4-003 | Python packages dùng `src/` layout và package lock riêng trong workspace | Import/test/release boundary rõ |
| D4-004 | Airflow thin DAG; ingestion/dbt/delivery chạy độc lập bằng CLI | Business logic không trở lại orchestration |
| D4-005 | dbt folders sources→staging→intermediate→core→marts→semantic_serving→ml | Không có daily/full/backup layer |
| D4-006 | Semantic contract tách khỏi Superset/Power BI; BI chỉ source-format assets | Metric/security parity và tool replaceability |
| D4-007 | Compose/config nằm dưới `infrastructure/`; Taskfile là public interface | Root gọn; Windows/Linux commands nhất quán |
| D4-008 | Không scaffold active Terraform/Kubernetes/Spark/Soda/OpenMetadata/Loki/Cube trước trigger | Giữ core nhỏ và trung thực |
| D4-009 | Không commit synthetic rows/runtime state/BI cache; chỉ generator/config/redacted evidence | Reproducibility, security và repo hygiene |
| D4-010 | Scaffold sau G4 theo manifest/milestone, không tạo empty tree hàng loạt | Mỗi folder có owner/interface/artifact thật |

## 3. Residual risks

| Risk | Impact | Mitigation/next gate |
|---|---|---|
| Planned tree rộng hơn MVP | Medium/High | Milestone-based scaffold; core first; no `.gitkeep` sprawl |
| Một người là nhiều CODEOWNERS role | Medium | Role-based self-review, critical external/second-pass review |
| Windows host và Linux containers | Medium | Taskfile, LF/editorconfig, path guard cross-platform |
| Package workspace tooling chưa POC | Medium | Phase scaffold smoke before locking uv choice |
| BI source formats/version control thay đổi | Medium | Artifact validator and optional path isolation |
| Existing `__pycache__` trong target tree | Low | Add ignore and cleanup after Git/scaffold approval |
| Production provider/IaC unknown | High | Keep production-reference neutral; ADR when authority exists |

## 4. Definition of Done Phase 4

- [x] Repository tree bao phủ Airflow, dbt, ingestion, CDC, Spark optional, infrastructure, monitoring, governance, metadata, docs, BI, notebooks, scripts, tests và CI/CD.
- [x] Mục đích/owner/interface/dependency từng module được mô tả.
- [x] Planned file manifest có acceptance gate.
- [x] Configuration/secrets/generated state boundaries rõ.
- [x] Task/CI/test/change-impact contracts rõ.
- [x] Greenfield/synthetic-only/README final-positioning controls rõ.
- [x] Optional services và production IaC có activation trigger.
- [x] Chủ dự án phê duyệt D4-001–D4-010 ngày 16/07/2026.

## 5. Không thuộc Phase 4

- Chưa scaffold root implementation files.
- Chưa pin/test version matrix thực tế.
- Chưa chạy Docker Compose/POC.
- Chưa viết MySQL synthetic schema/generator.
- Chưa thiết kế grain/keys/facts/dimensions chi tiết — thuộc Phase 5.
- Chưa hoàn thiện root README cuối — thuộc M17 sau toàn bộ implementation evidence.

## 6. Biên bản phê duyệt

- Chủ dự án đã phản hồi `CONFIRM PHASE 4` ngày 16/07/2026.
- D4-001–D4-010 trở thành đường cơ sở bắt buộc cho các phase sau.
- Mọi thay đổi phá vỡ quyết định Phase 4 phải được ghi nhận bằng change record/ADR phù hợp.

## 7. Điểm chuyển phase

G4 đã đóng. Phase 5 được phép bắt đầu; vẫn chưa được coi tài liệu thiết kế là runtime implementation hoặc bằng chứng production-ready.
