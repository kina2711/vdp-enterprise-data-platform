# Sổ tay quản trị thực thi Work Package

## 1. Thông tin tài liệu

| Thuộc tính | Giá trị |
|---|---|
| Mã tài liệu | DOC-001 |
| Work Package | WP-010 — Execution Governance |
| Phiên bản | 1.0.0 |
| Trạng thái | Đã phê duyệt tại R0-G1 ngày 2026-07-16 |
| Chủ sở hữu | Project Owner |
| Đối tượng sử dụng | Kiến trúc, Data Engineering, Analytics Engineering, DataOps, Governance, BI và người review |
| Phạm vi áp dụng | Toàn bộ Work Package từ R0 đến khi kết thúc dự án |

## 2. Mục đích

Sổ tay thiết lập một cơ chế thống nhất để đưa từng Work Package từ kế hoạch vào thực thi, kiểm soát WIP, ghi nhận bằng chứng, xử lý sai lệch và chỉ công nhận hoàn thành khi đáp ứng Definition of Done.

Mục tiêu kiểm soát cốt lõi là:

> Không Work Package nào được bắt đầu build khi chưa đạt Definition of Ready; không Work Package nào được công nhận hoàn thành khi chưa đạt Definition of Done và được đúng thẩm quyền phê duyệt.

## 3. Phạm vi và ngoài phạm vi

### 3.1. Trong phạm vi

- Trạng thái và chuyển trạng thái của Work Package.
- Definition of Ready (DoR) và Definition of Done (DoD).
- WIP limit, dependency, gate và quyền phê duyệt.
- Bằng chứng, review, waiver, escalation và change control.
- Quy ước branch, commit và Pull Request ở mức quản trị.
- Truy vết từ roadmap đến deliverable, test và gate.

### 3.2. Ngoài phạm vi

- Lựa chọn lại kiến trúc hoặc công nghệ đã được ADR phê duyệt.
- Quy trình vận hành production, incident, backup/restore hoặc DR chi tiết.
- CI/CD implementation; phần này thuộc WP-013.
- Evidence bundle và release manifest hoàn chỉnh; phần này thuộc WP-014.
- Phê duyệt business rule thay cho Domain Owner.

## 4. Nguyên tắc quản trị

1. **Một nguồn trạng thái:** work-package register và status artifact phải nhất quán.
2. **Evidence before claim:** không dùng nhận định chủ quan thay cho test hoặc bằng chứng tái lập được.
3. **WIP hữu hạn:** mỗi execution stream chỉ có một Work Package ở `IN_PROGRESS` hoặc `VALIDATING`.
4. **Tách quyết định và thực thi:** người thực hiện không tự phê duyệt gate hoặc waiver do chính mình tạo.
5. **Không vượt dependency:** package phụ thuộc chỉ được vào `READY` khi dependency bắt buộc đã đạt gate.
6. **Fail closed:** thiếu owner, acceptance criteria, data boundary hoặc test strategy thì không được build.
7. **Synthetic-only:** runtime, test, demo và benchmark không sử dụng dữ liệu thật.
8. **Greenfield:** deliverable mới là thiết kế độc lập; reference estate không phải code nền để di chuyển hoặc tái sử dụng.
9. **Sai lệch có thời hạn:** waiver phải có owner, hết hạn, compensating control và điều kiện đóng.
10. **Có thể tái lập:** lệnh kiểm tra, phiên bản, input và kết quả phải đủ để reviewer chạy lại.

## 5. Vai trò và quyền quyết định

| Vai trò | Trách nhiệm chính | Không được tự quyết |
|---|---|---|
| Project Owner | Duyệt scope, ưu tiên, gate cấp release, rủi ro chấp nhận và thay đổi roadmap | Không bỏ qua data boundary hoặc security critical control |
| Work Package Owner | Chịu trách nhiệm outcome, dependency, DoR/DoD và remediation | Không tự phê duyệt waiver do chính package yêu cầu |
| Implementer | Thiết kế chi tiết, triển khai, test, tài liệu hóa và cung cấp evidence | Không tự chuyển từ `REVIEW` sang `DONE` |
| Reviewer | Kiểm chứng scope, code, test, evidence, security và maintainability | Không phê duyệt ngoài chuyên môn/thẩm quyền được giao |
| Domain Owner | Duyệt business rule, KPI, grain, ngữ nghĩa và exception | Không thay thế kiểm tra kỹ thuật |
| Data Governance/Security Owner | Duyệt classification, access, retention, quality và data boundary | Không hạ severity khi chưa có risk acceptance hợp lệ |
| Release Owner | Xác nhận release gate, artifact integrity và khả năng rollback | Không release package chưa đạt gate bắt buộc |

### 5.1. Segregation of duties tối thiểu

- `Implementer` và `Gate Approver` phải được ghi riêng trong status artifact.
- Nếu dự án chỉ có một người, self-review phải được công khai là `SELF_REVIEW`, kèm validation tự động và checklist đầy đủ.
- Business semantic đang `OWNER_BLOCKED` không được tự động chuyển thành `CONFIRMED`.

## 6. State machine

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> READY: DoR đạt
    READY --> IN_PROGRESS: Owner cho phép bắt đầu
    IN_PROGRESS --> VALIDATING: Deliverable đã hiện thực
    VALIDATING --> REVIEW: Validation và evidence đạt
    REVIEW --> DONE: Gate approver chấp nhận
    REVIEW --> IN_PROGRESS: Yêu cầu sửa
    DRAFT --> CANCELLED: Scope bị loại bỏ
    READY --> BLOCKED: Dependency hoặc quyết định bị chặn
    IN_PROGRESS --> BLOCKED: Phát sinh blocker
    VALIDATING --> BLOCKED: Validation không thể tiếp tục
    BLOCKED --> READY: Blocker được giải quyết và DoR kiểm tra lại
```

### 6.1. Định nghĩa trạng thái

| Trạng thái | Ý nghĩa | Entry criteria | Exit authority |
|---|---|---|---|
| `DRAFT` | Scope đang hình thành | Có ID, owner dự kiến và outcome ban đầu | Work Package Owner |
| `READY` | Đủ điều kiện thực thi | Tất cả DoR bắt buộc đạt | Work Package Owner + Reviewer |
| `IN_PROGRESS` | Đang triển khai | Được owner cho phép; WIP limit còn chỗ | Work Package Owner |
| `VALIDATING` | Đã hiện thực, đang kiểm chứng | Deliverable tồn tại; test plan chạy được | Implementer |
| `REVIEW` | Đủ bằng chứng để xem xét gate | Validation bắt buộc pass; evidence hoàn chỉnh | Reviewer |
| `DONE` | Được phê duyệt hoàn thành | DoD đạt; gate được ký nhận | Gate Approver |
| `BLOCKED` | Không thể tiến triển hợp lệ | Blocker có owner và next action | Work Package Owner |
| `CANCELLED` | Dừng vĩnh viễn theo quyết định | Có lý do, impact và approver | Project Owner |

### 6.2. Chuyển trạng thái không hợp lệ

- `DRAFT → IN_PROGRESS`: bỏ qua DoR.
- `READY → DONE`: bỏ qua implementation, validation và review.
- `IN_PROGRESS → DONE`: thiếu validation và gate review.
- `BLOCKED → IN_PROGRESS`: chưa kiểm tra lại DoR.
- `REVIEW → READY`: phải dùng `REVIEW → IN_PROGRESS` nếu cần rework.
- Mọi chuyển trạng thái khác không xuất hiện trong state machine đều bị từ chối.

## 7. Definition of Ready

Work Package chỉ đạt DoR khi tất cả mục `MUST` dưới đây là `PASS` hoặc có waiver hợp lệ mà policy cho phép.

| Nhóm | Điều kiện bắt buộc | Waiver được phép |
|---|---|---|
| Identity | Có WP ID, tên, wave, owner, responsible và reviewer | Không |
| Outcome | Mục tiêu đo được, in-scope và out-of-scope rõ | Không |
| Dependencies | Prerequisite/dependency đã đạt hoặc có kế hoạch được duyệt | Có điều kiện |
| Deliverables | Path và loại artifact dự kiến rõ | Không |
| Acceptance | Acceptance criteria kiểm chứng được | Không |
| Testing | Test level, command dự kiến và failure behavior rõ | Không |
| Architecture | ADR/contract bắt buộc đã duyệt; reversal condition rõ khi cần | Có điều kiện |
| Data | Nguồn, classification, synthetic/real-data boundary và retention rõ | Không |
| Security | Secret, access, network/trust boundary và threat liên quan được nhận diện | Không với critical control |
| Operations | Safe stop, rollback/backout và observability tối thiểu rõ | Có điều kiện |
| Capacity | Effort, resource budget và WIP slot khả dụng | Có điều kiện |
| Blocker | Không còn blocker loại `MUST_RESOLVE_BEFORE_BUILD` | Không |

### 7.1. Kết luận DoR

- `PASS`: toàn bộ MUST đạt.
- `PASS_WITH_WAIVER`: chỉ khi waiver hợp lệ, chưa hết hạn và không liên quan data boundary/security critical.
- `FAIL`: thiếu ít nhất một MUST không thể waiver.

## 8. Definition of Done

Work Package chỉ đạt DoD khi:

| Nhóm | Điều kiện hoàn thành |
|---|---|
| Scope | Tất cả in-scope deliverable hoàn thành; out-of-scope không bị kéo vào ngầm |
| Correctness | Static/unit/integration/contract/security test phù hợp đã chạy và pass |
| Evidence | Có command, exit code, kết quả đã làm sạch và đường dẫn evidence |
| Documentation | README/runbook/contract/ADR/dictionary liên quan đã cập nhật |
| Governance | Ownership, classification, quality, lineage và retention được cập nhật khi có data asset |
| Security | Không có secret, credential, dữ liệu thật hoặc critical finding chưa xử lý |
| Operations | Logging, monitoring, failure behavior, rollback/backout được kiểm chứng theo phạm vi |
| Traceability | Requirement → WP → deliverable → test → gate truy vết được |
| Repository | Thay đổi được review; không có artifact ngoài scope hoặc file tạm không giải thích |
| Approval | Reviewer xác nhận; Gate Approver phê duyệt hoặc ghi rõ điều kiện |

`DONE` không đồng nghĩa production-ready toàn hệ thống. Nó chỉ xác nhận phạm vi Work Package đã đạt gate tương ứng.

## 9. WIP và dependency control

### 9.1. WIP limit

- Một execution stream chỉ có tối đa một package `IN_PROGRESS` hoặc `VALIDATING`.
- Package ở `REVIEW` không mở rộng scope; chỉ nhận remediation từ review.
- Cross-cutting package có thể chạy song song nếu không ghi cùng artifact và dependency đã rõ.
- Không mở package downstream chỉ để “chuẩn bị trước” khi upstream grain/contract còn chưa khóa.

### 9.2. Dependency

- Dependency `DONE`: downstream có thể đánh giá DoR.
- Dependency `REVIEW`: downstream chỉ được làm discovery không ghi runtime artifact.
- Dependency `BLOCKED`: downstream phải `BLOCKED` nếu phụ thuộc là bắt buộc.
- Thay đổi upstream sau khi downstream bắt đầu phải kích hoạt impact assessment.

## 10. Evidence và mức độ tuyên bố

| Tuyên bố | Evidence tối thiểu |
|---|---|
| File tồn tại | Path, checksum hoặc content inspection |
| Cấu hình hợp lệ | Parser/schema validation có exit code 0 |
| Code chạy | Command tái lập được, environment/version và sanitized output |
| Unit test pass | Test command, số test và kết quả |
| Integration healthy | Readiness probe và functional assertion |
| Data đúng | Contract, DQ test, reconciliation và provenance |
| KPI đúng | Metric contract, grain/date role, reconciliation và Domain Owner approval |
| Gate đạt | DoR/DoD checklist, reviewer, approver và unresolved risk |

Không lưu secret, row dữ liệu thật, PII hoặc internal credential trong evidence.

## 11. Waiver và exception

### 11.1. Điều kiện hợp lệ

Waiver phải có:

- ID duy nhất và Work Package liên quan.
- Control/requirement bị sai lệch.
- Lý do và các phương án đã xem xét.
- Impact, probability, severity và phạm vi ảnh hưởng.
- Compensating control có thể kiểm chứng.
- Owner, approver, ngày hiệu lực và ngày hết hạn.
- Điều kiện đóng và evidence.

### 11.2. Không được waiver

- Dùng dữ liệu thật cho runtime/test/demo.
- Commit secret hoặc credential.
- Bỏ qua critical security/privacy control.
- Công bố metric owner-blocked là certified.
- Tuyên bố test pass khi test chưa chạy hoặc fail.
- Tự ý thay đổi architecture decision không qua ADR/change control.

### 11.3. Vòng đời waiver

`PROPOSED → APPROVED → ACTIVE → CLOSED | EXPIRED | REJECTED`

Waiver hết hạn tự động mất hiệu lực; package liên quan phải quay về `BLOCKED` nếu control vẫn chưa đạt.

## 12. Escalation

| Mức | Trigger | Thời gian phản hồi mục tiêu | Người nhận |
|---|---|---|---|
| E1 | Thiếu thông tin nhưng có thể làm phần không phụ thuộc | Trong một chu kỳ làm việc | Work Package Owner |
| E2 | Blocker ảnh hưởng gate hoặc critical path | Trước khi tiếp tục build | Project Owner/Architecture |
| E3 | Security, privacy, dữ liệu thật, secret hoặc integrity risk | Dừng ngay | Security/Governance/Project Owner |
| E4 | Phạm vi, chi phí hoặc kiến trúc thay đổi đáng kể | Trước quyết định | Project Owner + Architecture Board |

## 13. Change control

Thay đổi sau khi Work Package đạt `READY` phải ghi:

1. Nội dung thay đổi và lý do.
2. Impact đến scope, dependency, test, security, cost và timeline.
3. ADR/contract cần cập nhật.
4. Người phê duyệt.
5. Trạng thái mới của package.

Scope tăng đáng kể phải quay về `DRAFT`; thay đổi implementation nhỏ có thể giữ `IN_PROGRESS` nếu acceptance criteria không đổi.

## 14. Branch, commit và review

- Branch: `work/wp-NNN-short-name`.
- Không làm trực tiếp trên `main`.
- Commit: `<type>(wp-NNN): <mô tả>`.
- Pull Request phải nêu objective, scope, out-of-scope, validation, risk và rollback/backout.
- Merge chỉ diễn ra khi gate tương ứng đạt và required checks pass.
- `main` đại diện cho baseline đã review, không nhất thiết là production deployment.

## 15. Quy trình thực thi chuẩn

```mermaid
flowchart LR
    A["Chọn Work Package"] --> B["Đánh giá DoR"]
    B -->|FAIL| C["Ghi blocker và owner"]
    C --> B
    B -->|PASS| D["Cho phép IN_PROGRESS"]
    D --> E["Triển khai trong scope"]
    E --> F["Validation và evidence"]
    F -->|FAIL| E
    F -->|PASS| G["Review DoD"]
    G -->|REWORK| E
    G -->|APPROVE| H["Đóng gate và DONE"]
```

## 16. Checklist vận hành mỗi Work Package

1. Tạo status artifact từ template.
2. Xác nhận WIP slot và dependency.
3. Đánh giá DoR, ghi evidence từng mục.
4. Chỉ sau khi DoR pass mới tạo implementation artifact.
5. Cập nhật trạng thái khi phát sinh blocker hoặc scope change.
6. Chạy validation theo test strategy.
7. Tổng hợp evidence không chứa dữ liệu nhạy cảm.
8. Đánh giá DoD.
9. Review và phê duyệt gate.
10. Cập nhật register, risk, decision và next package.

## 17. Truy vết WP-010

| Nguồn | Liên kết |
|---|---|
| Work-package register | `docs/implementation-plan/02-work-package-register.csv` — WP-010 |
| Document register | `docs/implementation-plan/05-document-register.csv` — DOC-001 |
| Status | `docs/program/status/WP-010.md` |
| Gate | `docs/program/gates/R0-G1.md` |
| Templates | `docs/program/templates/` |
| Validator | `scripts/governance/validate_execution_governance.py` |
| Unit tests | `tests/unit/governance/test_validate_execution_governance.py` |

## 18. Acceptance criteria của DOC-001

- State và transition không mơ hồ.
- DoR/DoD có điều kiện kiểm chứng được.
- WIP, dependency, waiver, escalation và evidence có owner/quy tắc rõ.
- Data boundary và các control không thể waiver được chỉ rõ.
- Template đủ để vận hành một package mà không cần diễn giải ngoài tài liệu.
- Validator và unit test pass.
- Gate R0-G1 được Project Owner review trước khi chuyển WP-010 sang `DONE`.
