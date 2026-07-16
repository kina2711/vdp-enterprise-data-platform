# Chiến lược thực thi

## 1. Outcome trước technology

Đơn vị bàn giao không phải “Kafka đã chạy” hoặc “dbt đã cài”, mà là một capability có source contract, dữ liệu synthetic, replay, model, quality, observability, owner và decision outcome được nghiệm thu. Booking MVP là thin vertical slice đầu tiên chứng minh toàn chuỗi.

## 2. Delivery principles

1. **Contract-first:** grain/key/time/change/delete/owner trước connector hoặc model.
2. **Synthetic-first:** scenario generator và expected result có trước integration test.
3. **Walking skeleton:** một booking event đi qua MySQL→CDC→Kafka→Iceberg Bronze/Silver→dbt Gold→semantic→BI trước khi scale breadth.
4. **Reconciliation-first:** control total và replay equivalence trước dashboard polish.
5. **Observability-with-code:** SLI, log, lineage và runbook được thêm cùng workload.
6. **Security-by-default:** secret, network, classification, RLS/CLS và audit là acceptance, không là hardening sau cùng.
7. **Designed ≠ Implemented ≠ Proven:** evidence label bắt buộc trên milestone/release.
8. **Reversible delivery:** artifact bất biến, migration forward-safe, LKG và rollback/rebuild path.

## 3. Release unit

Một release unit tối thiểu gồm:

- versioned source/data/metric contract;
- generator scenario và seed manifest;
- ingestion/model/orchestration code;
- unit, contract, integration, DQ, reconciliation và security tests;
- lineage/ownership/classification/SLO metadata;
- dashboard/consumer change nếu có;
- runbook, release note, evidence manifest và rollback decision.

Không release riêng dashboard nếu metric/model contract không cùng version hoặc đã certified trước đó.

## 4. Definition of Ready

Một work package chỉ chuyển `READY` khi:

- owner/accountable role được nêu;
- mục tiêu và measurable outcome rõ;
- upstream gate đã pass;
- source authority/grain/key/time/change/delete đủ cho scope;
- MUST business rule trong scope không còn owner blocker;
- classification/access/retention tạm thời hợp lệ;
- synthetic happy/boundary/failure scenarios được định nghĩa;
- acceptance evidence và rollback/rebuild path biết trước;
- capacity slot tồn tại và WIP không vượt giới hạn.

Exception chỉ qua waiver có expiry, risk owner và phần không được publish.

## 5. Definition of Done

`DONE_DESIGNED` chỉ áp dụng tài liệu. Execution milestone cần `DONE_PROVEN`:

- code/config/docs đã review;
- clean checkout/bootstrap pass;
- tests theo register pass và không flaky vượt policy;
- replay/backfill/reconciliation pass khi liên quan;
- secrets/PII/provenance scan pass;
- SLI/alert/runbook/lineage hoạt động;
- evidence bundle có commit, image digest, contract/model version, seed và result;
- residual risk được owner chấp nhận;
- demo decision scenario bằng synthetic data;
- rollback/restore được chạy hoặc chứng minh theo tier.

## 6. WIP limit cho mô hình một người

- Tối đa 1 work package build chính ở trạng thái `IN_PROGRESS`.
- Tối đa 1 discovery/owner-blocker package song song.
- Tối đa 1 maintenance/incident task khẩn cấp.
- Không mở domain mới khi release hiện tại còn Sev-1/Sev-2, reconciliation fail hoặc runbook thiếu.
- Mỗi tuần dành tối thiểu 20% capacity cho test, docs, refactor, security và evidence; không tính chúng là “việc sau”.

## 7. Stop-the-line conditions

Dừng promotion khi có: real-data provenance violation; secret/PII leak; contract breaking không có migration; duplicate/loss/reconciliation ngoài tolerance; RLS bypass; unbounded replay; backup không restore; KPI owner-blocked được publish; evidence không tái lập.

## 8. Change control

Thay đổi grain/key/time semantics, metric formula, PII class, retention, RPO/RTO hoặc component nền tảng cần ADR/decision update, impact analysis qua RTM, regression selection và reforecast. “Đang code rồi” không phải lý do bỏ gate.
