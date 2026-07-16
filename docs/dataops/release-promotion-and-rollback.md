# Release, Promotion và Rollback

## 1. Release unit

Một release manifest pin đồng bộ: application/package versions, container digests, dbt project/model contract version, event schemas, migrations, semantic/BI source artifact versions, config schema, observability rules và governance registry version.

## 2. Promotion

Build once → sign/checksum/SBOM → validate CI → deploy test-reference → migrations → smoke → integration/E2E → DQ/reconcile → security → selected restore → manual approval → promote same digests.

## 3. Deployment patterns

| Change | Pattern |
|---|---|
| Stateless service | recreate/rolling when runtime supports; readiness before traffic |
| DB metadata migration | backup + expand-contract + migration job + smoke |
| Event schema | backward-compatible first; dual consumer if major |
| dbt model | versioned target/publish pointer; affected partition build/reconcile |
| Semantic metric | new version + parity/UAT + consumer migration |
| BI | source-controlled import/export + dataset/report version + refresh test |

## 4. Rollback types

- **Code/image rollback:** previous digest if data/config remains compatible.
- **Config rollback:** previous validated config hash; secret rollback avoided if compromised.
- **Schema rollback:** usually expand-contract/forward fix; destructive down migration only proven safe.
- **Data rollback:** use Iceberg snapshot/publish pointer when semantically valid; not replace missing source changes.
- **Restore + replay:** for corrupt/lost state, separate recovery process.
- **Metric restatement:** version/period/owner notification; not a code-only rollback.

## 5. Last-known-good

Published data/BI uses atomic marker/pointer containing data-as-of, contract/model version, DQ/reconciliation. Failed build does not overwrite LKG. Consumer sees staleness and incident link. LKG cannot be served if privacy/security compromised.

## 6. Release decision

Go when required evidence pass, no unapproved critical vulnerability/exception, migrations/recovery clear, owner approval and rollback trigger defined. No-go when critical DQ/contract/security, unknown migration impact, restore path absent for stateful upgrade or source/consumer contract conflict.

## 7. Post-release

Observe error/freshness/lag/query/DQ/access for defined window; compare baseline; verify alerts; close change only after stable. Automatic rollback limited to well-understood stateless failures; data correctness rollback requires human impact assessment.

