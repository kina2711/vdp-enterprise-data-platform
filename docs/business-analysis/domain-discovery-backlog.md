# Backlog discovery theo domain

## Nguyên tắc ưu tiên

Ưu tiên theo: giá trị quyết định × khả năng có authority × mức giảm rủi ro nền tảng. Không mở đồng thời mọi domain. Booking/Operations là vertical slice; Identity và Finance foundation phải chạy song song có kiểm soát vì ảnh hưởng nhiều mart.

| Wave | Domain/workshop | Câu hỏi phải khóa | Owner | Prerequisite | Output/exit |
|---:|---|---|---|---|---|
| 0 | Governance/ownership | Data/Metric Owner, steward, approval SLA | Project Owner | G8 | RACI và sign-off route |
| 1A | Booking lifecycle | State, transition, reschedule, cancel, no-show, walk-in | Operations | Process walkthrough | Approved state matrix/rules |
| 1B | Booking source | Base tables, keys, joins, timestamps, delete semantics | Source SME + DE | 1A glossary | Source contract + STM field level |
| 1C | Branch/employee | Serving/selling/caring; assignment/allocation | Operations/HR/Sales | 1A | Role matrix + bridges |
| 1D | Booking decisions | SLA, bottleneck, action owner/threshold | Operations + BI | 1A–1C | KPI/driver tree/UAT |
| 2A | Customer identity | Keys, evidence, survivorship, merge/unmerge | Data Governance | Owner RACI | Identity contract + stewardship SOP |
| 2B | Sales/order | Header/line/status/void/discount/tax | Sales | Identity linkage | Sales lifecycle/rules |
| 2C | Payment/refund | Payment authority/status; refund/reversal | Finance | 2B | Cash ledger/reconciliation rules |
| 3A | Inventory | Movement types, UOM, transfer, opening balance | Inventory | Product master | Movement contract + balance UAT |
| 3B | Product/service | SKU/service classification, hierarchy, effective date | Inventory/Operations | 2B/3A | Conformed master rules |
| 4A | AR/Finance | Open item, due date, aging, recognition, close | Finance | Payment source | AR/revenue contracts |
| 4B | COGS/cost | Costing method, operating allocation, restatement | Finance | Order line + inventory | Margin metric contract |
| 5A | Ads platforms | Grain, timezone, currency, late adjustment | Marketing | API access | Ads source contracts |
| 5B | Pancake | Lead/conversation/booking identifiers and history | Marketing/CSKH | API access | Lead source contract |
| 5C | Attribution | Touchpoint, window, model, experiment/control | Marketing/Finance | 5A/5B + order | Versioned attribution contract |
| 6A | Loyalty | Ledger, expiry, tier, redemption, promotion cost | Loyalty/Finance | Customer identity | Loyalty contracts/UAT |
| 6B | Customer analytics | Cohort, repeat, churn, CLV, RFM action | Customer/Finance | 2A/2C/4B | Metric/action contracts |
| 7 | Customer support | Ticket state, channel, SLA calendar/pause/reopen | CSKH | Identity | Ticket/SLA contract |
| 8 | Executive analytics | Outcome/driver tree, target, action governance | Executives/BI | Certified domain metrics | Executive semantic/dashboard spec |
| 9 | AI-ready | Label/horizon/point-in-time/privacy/reuse | AI Data Consumer | Certified curated marts | Feature dataset contract |

## Workshop packet chuẩn

Mỗi workshop phải có trước: one-page problem statement, BPMN/use case hiện tại, thuật ngữ tranh chấp, source structure catalog không chứa row data, ví dụ synthetic edge cases và danh sách quyết định. Sau workshop: cập nhật rule/source/STM/RTM/UAT/decision log; không chỉ lưu biên bản.

## Definition of Ready cho implementation một domain

Owner được nêu tên; grain/key/time/change/delete/source authority được xác nhận; business rules và exception có testable acceptance; CDE/classification/access rõ; metric/action contract rõ; synthetic scenarios bao phủ happy/boundary/failure; không còn MUST blocker.
