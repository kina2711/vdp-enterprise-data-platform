# Phương pháp Business Analysis và Quản lý Bằng chứng

## 1. Discovery loop

1. Xác định stakeholder, quyết định, cadence và consequence.
2. Mô tả current evidence/reference và pain point, không copy solution cũ.
3. Vẽ future process/happy path và exception.
4. Chốt business object, lifecycle, grain, time và owner.
5. Viết requirement/rule/acceptance trước source mapping/SQL.
6. Đánh giá source authority/change/completeness/privacy.
7. Trace model/contract/DQ/KPI/action.
8. Review/sign-off hoặc giữ blocker/unknown.

## 2. Evidence priority

Executable source/config → DDL/schema → Tableau flow metadata → structural profiles → domain docs → stakeholder decision. Khi xung đột, ghi conflict; không chọn nguồn tiện nhất.

## 3. Status and promotion

| Status | Dùng được cho | Không được dùng cho |
|---|---|---|
| `OBSERVED` | mô tả artifact/current evidence | khẳng định business correctness |
| `INFERRED` | câu hỏi, design candidate, synthetic scenario | published rule/metric |
| `PROPOSED` | target requirement/process cần review | production claim |
| `CONFIRMED` | baseline đã được authority phù hợp duyệt | vượt ngoài scope quyết định |
| `BLOCKED_BY_OWNER` | visibility/critical path | implementation authoritative |
| `UNKNOWN` | quản lý gap | impute/default âm thầm |

Promotion cần decision/approver/date/version/evidence và impacted traceability update.

## 4. Requirement quality

Mỗi requirement phải atomic, testable, value-linked, owner-known, priority/status rõ, không trộn solution khi chưa cần. Acceptance dùng observable outcome và synthetic scenario; tránh “system user-friendly/fast/accurate” không đo được.

## 5. Rule quality

Rule có term/object/grain/time/trigger/logic/inclusion/exclusion/exception/effective version/owner/source/test. Rule tính cash-in/refund/identity/tier/attribution/cost không được phê duyệt bởi BA/Architect thay Business Owner.

## 6. Process notation

Mermaid dùng BPMN-like swimlane vì Markdown không thực thi BPMN 2.0 XML. Diagram vẫn thể hiện pools/lanes, start/end events, tasks, gateways, messages, data objects và exception. BPMN executable có thể tạo sau nếu tool requirement xuất hiện.

## 7. Change control

Requirement/rule/source/mapping change tạo version, impact analysis tới model/test/KPI/dashboard, owner approval và restatement/deprecation nếu published. Open question không bị đóng chỉ vì deadline.

## 8. Data safety

Chỉ dùng structural evidence sanitize. Data dictionary/mapping không chứa real example, distinct value, credential, hostname hoặc embedded spreadsheet content. Synthetic test scenarios độc lập.

