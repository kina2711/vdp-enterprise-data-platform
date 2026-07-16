# Artifact, SBOM và Provenance

## 1. Artifact inventory

Container images; Python packages/lockfiles; dbt manifest/catalog/run results; event/table contracts; SQL migrations; semantic YAML; Superset source exports; Power BI source-format artifacts when enabled; config schemas; Prometheus rules/Grafana source; docs; release/evidence manifest.

Runtime data, volume, raw rows, DB dump, Kafka payload, BI cache, logs and secrets không phải release artifact.

## 2. Release manifest fields

Release ID/version/time/commit; component name/type/version/digest; source/build workflow/run; dependencies/SBOM URI/checksum; config schema compatibility; contract/model/registry versions; tests/evidence; approver; known issues/exceptions; rollback artifact.

## 3. SBOM

Generate for custom images/packages in SPDX/CycloneDX compatible format. Record OS/application dependencies, licenses and source. Upstream image SBOM if unavailable thì scanner output + digest, không tuyên bố complete SBOM.

## 4. Provenance

Use isolated CI builder, pinned actions/base images/dependencies, minimal permissions, reproducible inputs, immutable artifact registry. Attestation/signing chỉ claim khi implementation verifies signature at promotion; checksum alone không gọi là signed supply chain.

## 5. Retention

Keep current + rollback releases and evidence per approved release/audit policy; avoid indefinite CI artifacts. Vulnerability finding must map SBOM component → deployed release/environment.

## 6. Verification

Before deploy: resolve digest, verify checksum/signature where enabled, manifest matches environment, no mutable tag, no secret/forbidden file, supported compatibility, SBOM scan policy and expected publisher identity.

