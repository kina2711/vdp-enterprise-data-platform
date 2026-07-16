# Nguyên tắc và Operating Model Data Governance

## 1. Mục tiêu

Governance nhằm làm dữ liệu đáng tin, tìm được, dùng đúng mục đích, thay đổi có kiểm soát và có người chịu trách nhiệm. Governance không nhằm tạo nhiều biểu mẫu hoặc chặn mọi thay đổi.

## 2. Mười hai nguyên tắc

| ID | Nguyên tắc | Control bắt buộc |
|---|---|---|
| GOV-01 | Ownership trước tooling | Không onboard/publish asset thiếu accountable owner |
| GOV-02 | Control theo rủi ro | Restricted/finance/identity nghiêm hơn synthetic public-like data |
| GOV-03 | Metadata as code | Registry/contract/rule version trong Git; generated catalog không là source duy nhất |
| GOV-04 | Least privilege + purpose limitation | Role, domain, classification, purpose, environment cùng quyết định access |
| GOV-05 | Privacy by design | Giảm PII, tokenize sớm, không phát tán xuống mart |
| GOV-06 | Quality có hậu quả | Critical failure chặn publish; mọi alert có owner/runbook |
| GOV-07 | Lineage có thể kiểm chứng | Runtime + design + semantic lineage, có coverage và stale detection |
| GOV-08 | Change minh bạch | Breaking change có version, impact, approval, deprecation |
| GOV-09 | Exception có hạn | Waiver có reason, compensating control, owner và expiry |
| GOV-10 | Evidence, không tuyên bố | Approval/test/access/restore có artifact timestamped |
| GOV-11 | Synthetic vẫn thực hành security thật | Dữ liệu giả customer/HR/biometric được phân loại như thật để test control |
| GOV-12 | Greenfield độc lập | Legacy chỉ là reference frame; không governance/tắt hệ thống tham chiếu |

## 3. Governance forums

| Forum | Cadence mô phỏng | Thành phần | Decision rights | Output |
|---|---|---|---|---|
| Data Governance Council | hàng tháng / theo critical change | Owner, Architect, Governance, Security, domain leads | policy, cross-domain conflict, critical exception | decision record, risk acceptance |
| Domain Data Forum | hai tuần | Data Owner, Steward, AE/DE, BI/BA | CDE, glossary/rule, quality threshold, consumer priority | approved domain backlog |
| Contract Change Review | theo PR | producer, consumer owners, Architect, Steward | compatibility, version, deprecation | contract approval |
| Data Quality Triage | theo incident/tuần | Steward, DE/AE, DataOps, impacted owner | severity, containment, remediation | incident/evidence/PIR |
| Access Review | hàng quý / trigger | data owner, security, platform custodian | grant/revoke/recertify | access evidence |

Trong portfolio một người, forum là checklist và decision log theo role-hat; critical decisions cần second-pass review tách phiên hoặc reviewer ngoài nếu có thể.

## 4. Decision workflow

```mermaid
flowchart LR
    A["Request / issue / change"] --> B["Classify risk, domain, asset"]
    B --> C["Owner + steward assigned"]
    C --> D["Impact: contract, lineage, CDE, consumers"]
    D --> E{"Decision authority"}
    E -->|normal| F["Domain approval"]
    E -->|critical/cross-domain| G["Governance Council"]
    F --> H["Implement controls + tests"]
    G --> H
    H --> I["Evidence and publish gate"]
    I --> J["Monitor and review"]
```

## 5. Governance scope theo asset tier

| Tier | Ví dụ | Minimum governance |
|---|---|---|
| T0 experiment/private | notebook/query tạm, không publish | owner, expiry, no-real-data, no downstream dependency |
| T1 protected internal | staging/intermediate/core candidate | technical owner, classification, contract/schema, tests, lineage |
| T2 published domain | booking/customer/inventory mart | business owner+steward, SLA, DQ, retention/access, consumer/deprecation |
| T3 critical/regulated-like | identity, finance, HR, biometric-like, executive KPI | T2 + CDE, audit, segregation, enhanced approval, incident/RTO path |

## 6. Policy hierarchy

Enterprise/project policy → domain standard → asset contract → implementation config → runtime evidence. Lower level không được làm yếu policy cao hơn; exception phải được cấp ở đúng authority.

## 7. Definition of effective governance

Không đo thành công bằng số asset catalog. Đo bằng published coverage, time-to-owner, contract breaking changes bị chặn, DQ MTTD/MTTR, access recertification, exception overdue, lineage impact accuracy và consumer adoption.

