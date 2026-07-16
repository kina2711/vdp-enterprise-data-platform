# Nguyên tắc kiến trúc VDP

**Mã tài liệu:** VDP-P2-PRN-001  
**Phiên bản:** 1.0  
**Trạng thái:** Đề xuất để phê duyệt tại G2

## 1. Invariant bắt buộc

Invariant là điều phải đúng dù Phase 3 chọn công nghệ nào.

| ID | Nguyên tắc | Hệ quả thiết kế | Kiểm chứng |
|---|---|---|---|
| AP-001 | Greenfield độc lập | Không migration/cutover/rebuild legacy; source mới là synthetic hoặc contract bên ngoài rõ | README/ADR/diagram không tạo claim sai |
| AP-002 | Synthetic-only runtime | Không service, test, BI hoặc benchmark đọc `VDP_Base/dataset/**` | CI provenance/path guard và clean-machine test |
| AP-003 | Business decision trước technology | Capability/NFR/grain/contract đi trước product | ADR phải trace về requirement và benchmark |
| AP-004 | Contract tại mọi boundary | Source, event, table, metric và reverse delivery có version/owner/compatibility | Contract test và breaking-change gate |
| AP-005 | Raw bất biến khi cần replay/audit | Không overwrite raw event/envelope; correction là event/version mới | Replay tạo cùng logical outcome |
| AP-006 | Orchestration không sở hữu business SQL | Scheduler điều phối; transformation nằm trong model/package có test | DAG mỏng, deterministic, idempotent |
| AP-007 | Một canonical truth cho mỗi grain | Không có full/7days/daily cạnh tranh; snapshot/aggregate phải derive và reconcile | Control total và consumer ownership |
| AP-008 | Event time khác processing time | Booking, check-in, service, order, payment/cash-in và allocation giữ timestamp riêng | Temporal test, role-playing date |
| AP-009 | Identity không đồng nhất với phone | Source key, crosswalk, match evidence, survivorship, collision và merge audit | Identity exception test và steward workflow |
| AP-010 | Metric tính ở lớp được governance | BI chỉ giữ presentation logic; metric có owner/version/filter/time/grain | Superset/Power BI parity test |
| AP-011 | Publish atomically | Consumer chỉ thấy dataset/run đã thành công và được reconcile | Stage-and-publish hoặc snapshot version pointer |
| AP-012 | Idempotent, replayable, bounded | Retry/restart/backfill không đổi logical outcome; window có điểm bắt đầu/kết thúc | Failure injection và replay test |
| AP-013 | Security theo data classification | Raw PII/HR/biometric/finance không dùng cùng quyền với curated BI | RBAC/ABAC, masking, audit và purpose limitation |
| AP-014 | Observability đo data outcome | Job xanh chưa đủ; phải đo freshness, completeness, reconciliation, schema, lineage | SLI/SLO và data-quality event |
| AP-015 | Control-first, tool-later | Không cài catalog/DQ/log stack nếu chưa có owner/remediation | Adoption và MTTR gate trước mở rộng |
| AP-016 | Scale theo bằng chứng | Distributed compute/lakehouse chỉ khi benchmark và workload chứng minh | Phase 3 POC có threshold/reversal condition |
| AP-017 | Local không đồng nghĩa production HA | Compose phục vụ development/integration; production-reference có boundary riêng | Deployment docs và claim review |
| AP-018 | Reverse delivery là product contract | Không truncate/rebuild outbox; có event/delivery ID, ack, retry, DLQ và replay | Delivery ledger reconciliation |

## 2. Nguyên tắc đơn giản hóa

Khi hai phương án đều đáp ứng requirement, chọn phương án:

1. ít stateful service hơn;
2. dễ bootstrap/restore/upgrade hơn;
3. có ownership rõ hơn;
4. ít duplicate data truth hơn;
5. có đường thoát và migration cost thấp hơn;
6. phù hợp năng lực một người 15–20 giờ/tuần;
7. vẫn cho phép scale-out theo trigger đo được.

## 3. Nguyên tắc phân lớp

- **Landing/raw:** bảo tồn nguồn, metadata ingestion và khả năng replay.
- **Standardized:** một nguồn, rename/type/dedup/delete semantics, không tích hợp business xuyên nguồn.
- **Core/integration:** canonical identity, conformed dimension và event/fact xuyên nguồn.
- **Curated/mart:** phục vụ một business process/decision với grain rõ.
- **Semantic:** metric, dimension compatibility, access và version thống nhất.
- **Serving:** dashboard/API/export/reverse delivery; không tự phát minh business truth.

## 4. Nguyên tắc đối với daily/full/7days

Tên refresh không được là business entity. Mỗi artifact legacy phải được thay bằng một trong:

- immutable event/change log;
- current-state projection;
- SCD dimension;
- periodic snapshot fact có quyết định point-in-time rõ;
- derived aggregate/materialized view có benchmark;
- transient intermediate;
- loại bỏ.

## 5. Nguyên tắc phê duyệt ngoại lệ

Ngoại lệ phải có ID, requirement bị ảnh hưởng, owner, lý do, risk, mitigation, expiry/review date và exit plan. Không dùng “portfolio demo” làm lý do bỏ security, correctness hoặc data boundary.

