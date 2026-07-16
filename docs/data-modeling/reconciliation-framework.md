# Khung Reconciliation và Control Totals

## 1. Mục tiêu

Pipeline “thành công” chưa chứng minh dữ liệu đúng. Mỗi lần publish phải chứng minh completeness, uniqueness, balance, semantic consistency và timeliness từ source contract đến mart.

## 2. Reconciliation ledger

Grain: một `run_id + control_id + source/target asset + comparison window + contract version`.

Các field: expected/actual value, absolute/relative delta, tolerance, status, severity, owner, evidence URI, code/contract version, watermark/offset, as-of time, remediation ticket và approved exception.

## 3. Control catalog

| Domain | Control equation/check | Grain/window | Severity |
|---|---|---|---|
| CDC/raw | source change count ≈ raw unique offsets; no offset gap | source object/partition/window | Critical |
| API | pages/items/checksum vs API metadata; cursor continuity | endpoint/extract window | Critical cho Pancake/Ads |
| Standardization | input unique records = output active+deleted+rejected | source object/run | High |
| Booking | lifecycle event unique; terminal status consistency; accumulating milestones derive từ event | booking/window | Critical |
| Sale | source signed line amount = core signed amount by currency/entity/date role | document/period | Critical |
| Return | return amount/qty ≤ policy-allowed original exposure; unresolved link visible | original line/period | Critical |
| Payment | payment signed total = allocation + unallocated by currency | payment | Critical |
| Employee allocation | sum allocation ratio/amount = approved denominator | economic line/rule version | Critical |
| Receivable | opening + debit - credit = closing; snapshot = ledger as-of | document/date/currency | Critical |
| Inventory | opening + in - out ± adjustment = closing | item/location/owner/date | Critical |
| Service card | issued + transfer in - consume - transfer out ± adjust = remaining | entitlement/as-of | High/Critical |
| Loyalty | point ledger signed sum = balance; tier intervals no overlap | account/program/as-of | High |
| Identity | source records = mapped + unresolved + rejected; no active overlap | source/customer/run | Critical |
| Funnel | stage counts traceable; unmatched/ambiguous separately reported | cohort/channel/period | High |
| Margin | revenue - refund - COGS - allocated costs = margin; completeness status | decision grain/period | Critical trước publish |

## 4. Tolerance

Finance/control totals mặc định exact theo currency precision sau thống nhất rounding. Event count có tolerance 0 trừ source contract chứng minh eventual delay; delay không được biến thành vĩnh viễn. Ratio DQ dùng numerator/denominator và sample size. Approved tolerance phải có owner/version/expiry, không hard-code phân tán.

## 5. Reject/quarantine

Bad record không bị drop im lặng. Quarantine giữ record locator, rule, severity, first/last seen, owner, remediation status và replay link; PII được redact. Critical contract breach chặn publication, warning có thể publish kèm quality status nếu owner cho phép.

## 6. Synthetic scenario suite

- happy path lead→booking→service→sale→payment;
- cancel/reschedule booking cũ;
- duplicate/out-of-order CDC;
- return toàn phần/một phần sau kỳ;
- multiple payments/multiple orders/unallocated cash;
- shared phone, changed phone, false-match candidate, merge/unmerge;
- service card issue/consume/reverse/expire/transfer;
- inventory transfer/negative/late adjustment/count variance;
- internal cross-brand và consignment;
- missing Ads cost/COGS và currency/timezone boundary.

## 7. Publish gate

Asset published khi schema/contract tests pass, critical reconciliation pass, warning within approved tolerance, freshness đạt, owner known, lineage emitted và no-real-data/provenance guard pass. Dashboard cache chỉ refresh sau publish marker; failure giữ last-known-good và hiển thị staleness.

## 8. Root-cause lineage

Alert phải drill từ metric delta → mart partition → core keys → standardized record → raw offset/file/page → source contract/run, đồng thời chỉ ra owner/runbook. Đây là data observability, không chỉ infrastructure monitoring.

