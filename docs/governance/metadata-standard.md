# Tiêu chuẩn Metadata

## 1. Metadata domains

| Nhóm | Trường bắt buộc |
|---|---|
| Identity | asset ID, name, type, version, lifecycle state |
| Business | description, terms, domain, purpose, decisions, owner/steward |
| Technical | platform/catalog/schema/object, columns/types, grain/key/time, partitions |
| Operational | freshness, run/job, last success, volume, quality status, SLO |
| Governance | classification, CDE, access, retention, contract, policy, exception |
| Lineage | upstream/downstream, transformation, semantic/dashboard exposure |
| Change | created/updated/effective, commit, contract version, deprecation |

## 2. Metadata completeness tiers

- Private: technical identity + owner + classification.
- Protected: schema/grain/key/time + contract + technical lineage + tests.
- Published: business meaning/consumer/SLO + CDE/access/retention + semantic lineage + quality/reconciliation + change policy.

## 3. Authoritative sources

| Metadata | Authority |
|---|---|
| Model/column/test/owner/exposure | dbt YAML/manifest + registry |
| Source/event schema | contract repo + Apicurio registry |
| Runtime job/dataset lineage | OpenLineage event store |
| Business term/rule/CDE | governance/BA registries approved by owner |
| Access/grant observed | platform/Trino/BI audit exports |
| Quality result | test/reconciliation ledger |
| Dashboard dependency | Superset/Power BI source metadata + declared exposure |

Generated catalog is indexed view, not source of truth. Conflict produces drift alert.

## 4. Description quality

Description phải trả lời entity/event gì, grain, business meaning, unit/time, exclusions và caveat. Cấm mô tả vòng tròn (“revenue là revenue”), viết `TBD` cho published asset hoặc chứa sample direct identifiers.

## 5. Tag taxonomy

`domain:*`, `classification:*`, `cde:*`, `criticality:*`, `lifecycle:*`, `source:*`, `purpose:*`, `retention:*`, `owner:*`. Tag có controlled vocabulary/version; không tạo synonym tự phát như `PII`, `personal`, `sensitive_customer` cho cùng nghĩa.

## 6. Metadata quality rules

Unique asset ID; owner role resolvable; published description đầy đủ; every column classification; CDE links valid; contract/version matches runtime; no orphan exposure; no broken lineage edge; retention/access references exist; timestamp freshness measurable; deprecated asset has replacement/deadline.

## 7. Localization

Identifier/code dùng English `snake_case`; business descriptions/glossary/tài liệu dùng tiếng Việt. Synonym tiếng Anh có thể lưu để search, nhưng owner-approved term tiếng Việt là định nghĩa chính cho project.

