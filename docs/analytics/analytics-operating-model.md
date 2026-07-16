# Analytics Operating Model

## 1. Analytics là sản phẩm quyết định

Đơn vị quản trị là `Decision Product`, gồm persona + decision moment + KPI/driver + data product + diagnostic path + action workflow + success measurement. Dashboard là một interface, không phải toàn bộ sản phẩm.

## 2. Lifecycle

```mermaid
flowchart LR
    I["Intake: business problem"] --> D["Decision & question framing"]
    D --> K["KPI/driver tree"]
    K --> C["Metric/source/mart contracts"]
    C --> V["Validation & reconciliation"]
    V --> X["UX/wireframe + access"]
    X --> U["Decision-scenario UAT"]
    U --> P["Certified publish"]
    P --> A["Adoption/action/outcome monitoring"]
    A --> R["Review, improve or retire"]
```

## 3. Vai trò

| Vai trò | Accountable cho |
|---|---|
| Business Owner | Quyết định, policy, target, action và business outcome |
| Metric Owner | Definition/formula/grain/time/filter/threshold/version |
| Data Owner/Steward | Source authority, quality, classification, issue disposition |
| Analytics Product Owner | Persona, workflow, prioritization, adoption và UAT |
| Analytics Engineer | Mart/semantic implementation, tests, lineage, reconciliation |
| BI Developer | UX, visualization, drill, RLS, caching và parity |
| Business Analyst | Problem/question/process/rule/acceptance facilitation |
| DataOps/Security | Freshness, availability, performance, audit và access controls |

Trong project một người, các role-hat vẫn phải ký ở thời điểm khác nhau và evidence ghi rõ vai trò đang thực hiện.

## 4. Intake scoring

`Priority = Decision Value × Frequency × Affected Scope × Evidence Readiness ÷ Effort/Risk`.

Không ưu tiên chỉ vì executive yêu cầu nhiều KPI. Use case có action owner, dữ liệu sẵn và feedback loop rõ được ưu tiên trước.

## 5. Cadence

| Cadence | Product | Decision |
|---|---|---|
| Intraday/15–60 phút | Booking, SLA, stock exception | Điều phối người/công việc/hàng |
| Daily | AR collection, campaign pacing, CSKH queue | Ưu tiên exception và ngân sách ngắn hạn |
| Weekly | Funnel, inventory health, customer care, branch performance | Điều chỉnh process/capacity/campaign |
| Monthly/close | Revenue/margin, loyalty economics, executive | Phân bổ nguồn lực và policy |
| Quarterly | Cohort/CLV/program effectiveness | Chiến lược và investment review |

Freshness phải theo decision cadence; không yêu cầu near-real-time cho metric kế toán tháng.

## 6. Certification gate

Certified product cần: business/metric owner; question/action; metric contract; authoritative sources; mart grain; DQ/reconciliation; semantic definition; RLS/CLS; freshness; anomaly threshold; dashboard UAT; runbook; change/version; adoption/outcome measure.

## 7. Adoption và value

Đo: decision completion rate, time-to-decision, drill-to-action conversion, action closure SLA, repeat usage by persona, reduction in manual reconciliation, exception aging, false-alert rate và business outcome delta. View count không phải success metric duy nhất.

## 8. Retirement

Dashboard/metric bị deprecate khi decision không còn, source/definition thay đổi, adoption thấp không có owner, hoặc trùng sản phẩm khác. Phải có consumer notice, replacement và archive evidence; không để “zombie dashboards”.
