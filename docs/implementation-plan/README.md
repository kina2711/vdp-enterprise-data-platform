# Phase 9 — Kế hoạch triển khai chi tiết

**Mã bộ tài liệu:** VDP-P09-IMP  
**Phiên bản:** 1.0  
**Ngày lập:** 16/07/2026  
**Trạng thái:** Đã được chủ dự án phê duyệt tại G9 ngày 16/07/2026  
**Phạm vi:** Kế hoạch triển khai greenfield, synthetic-only từ bootstrap đến release; chưa thực thi code/runtime  
**Authority:** Roadmap VDP đã duyệt, quyết định G2–G8 và requirement traceability Phase 8

## 1. Mục đích

Phase 9 biến thiết kế đã duyệt thành một hệ thống thực thi có thể giao việc và nghiệm thu. Mỗi work package phải trả lời được: xây cái gì, tạo file nào, code gì, phụ thuộc gì, owner nào, test/evidence nào chứng minh hoàn thành, rủi ro nào có thể dừng release và điều kiện rollback là gì.

Phase này **không** cấp quyền tự động code pipeline, dựng dịch vụ, kết nối API thật hoặc publish KPI còn thiếu owner approval. Sau G9, việc triển khai phải đi từng execution gate và giữ WIP limit.

## 2. Bộ tài liệu

| File | Vai trò |
|---|---|
| [00-execution-strategy.md](00-execution-strategy.md) | Nguyên tắc delivery, release unit, WIP, DoR/DoD và stop-the-line |
| [01-release-wave-plan.md](01-release-wave-plan.md) | Release train từ foundation đến enterprise/portfolio |
| [02-work-package-register.csv](02-work-package-register.csv) | Register work package có owner, dependency, effort, gate và outcome |
| [03-milestone-specifications.md](03-milestone-specifications.md) | Đặc tả chi tiết từng milestone: mục tiêu, code, docs, tests, risk, DoD |
| [04-directory-and-code-register.csv](04-directory-and-code-register.csv) | Danh sách thư mục/file source code phải tạo theo work package |
| [05-document-register.csv](05-document-register.csv) | Tài liệu cần hoàn thiện/cập nhật và acceptance |
| [06-test-and-evidence-register.csv](06-test-and-evidence-register.csv) | Test suite, evidence bundle và pass criteria |
| [07-dependency-and-critical-path.md](07-dependency-and-critical-path.md) | Dependency graph, critical path, parallelism và forbidden concurrency |
| [08-capacity-complexity-and-estimation.md](08-capacity-complexity-and-estimation.md) | Capacity một người, effort range, risk reserve và reforecast |
| [09-environment-promotion-and-release.md](09-environment-promotion-and-release.md) | Môi trường, promotion, rollback và release checklist |
| [10-risk-register.csv](10-risk-register.csv) | Risk/trigger/mitigation/contingency/owner theo execution |
| [11-requirement-to-work-package.csv](11-requirement-to-work-package.csv) | 42 requirements ánh xạ sang delivery/evidence |
| [12-blocker-resolution-plan.csv](12-blocker-resolution-plan.csv) | Owner blockers, workshop/POC, deadline tương đối và unlock condition |
| [13-file-creation-sequence.md](13-file-creation-sequence.md) | Thứ tự tạo file để tránh scaffold rỗng và dependency giả |
| [14-gantt-and-release-calendar.md](14-gantt-and-release-calendar.md) | Mermaid Gantt target 50 tuần và risk-adjusted interpretation |
| [phase-9-quality-gate.md](phase-9-quality-gate.md) | Quyết định D9, QA, residual risks và điểm dừng G9 |

## 3. Cách đọc

1. `00` và `01` xác định cách delivery và release outcome.
2. `02` là machine-readable control plane của kế hoạch.
3. `03` là execution brief con người đọc cho từng milestone.
4. `04`–`06` trả lời chính xác file/code/docs/test/evidence.
5. `07`–`09` kiểm soát dependency, capacity và promotion.
6. `10`–`12` nối risk, requirement và blocker với execution.
7. `13`–`14` chỉ rõ thứ tự và timeline.

## 4. Ranh giới bất biến

- Không sử dụng bất kỳ dòng dữ liệu thật nào từ `VDP_Base/dataset/**` trong generator, fixture, test, demo, benchmark hoặc platform.
- Không gọi target là migration, replacement, successor, rebuild hoặc modernization tại chỗ.
- Không sao chép 38 DAG, 83 staging tables hay 7 Tableau flows nguyên trạng; chỉ chuyển nghĩa đã được phê duyệt vào thiết kế mới.
- Không triển khai logic `BLOCKED_BY_OWNER` như một mặc định “tạm thời”.
- Không gọi Docker Compose local là production HA.
- Không bật toàn bộ optional stack cùng lúc; mỗi component phải qua activation trigger.

## 5. Điểm dừng

G9 đã được phê duyệt. Kế hoạch trở thành execution baseline; việc tạo code/runtime vẫn phải đạt DoR và được thực hiện theo release gate. Phase 10 — Business Analytics & Decision Support được phép bắt đầu ở mức thiết kế.
