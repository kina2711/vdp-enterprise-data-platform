# Chiến lược CI/CD

## 1. Pipelines

```mermaid
flowchart LR
    PR["Pull request"] --> S["Static/unit/contract/security/docs"]
    S --> A["Affected dbt/integration tests"]
    A --> M["Merge main"]
    M --> N["Nightly/full profile tests"]
    N --> RC["Release candidate artifacts"]
    RC --> T["Test-reference deploy/drills"]
    T --> G["Manual release gate"]
    G --> P["Production-reference promotion when environment exists"]
```

## 2. PR blocking gates

- repository/config/docs/schema validation;
- format/lint/type/unit;
- source/event/data contracts and compatibility;
- dbt parse/compile/unit/affected tests;
- secret/dependency/license/image/config/forbidden path scans;
- governance metadata/owner/CDE/retention references;
- change-impact required jobs; no hidden skip.

Heavy CDC/E2E/performance/restore run selective/nightly/release, nhưng relevant critical change không merge nếu thiếu required evidence.

## 3. Change-impact routing

| Change | Extra gates |
|---|---|
| Contract/schema/event | producer + consumers + registry compatibility + replay |
| Generator | determinism/PK-FK/temporal/provenance + affected E2E |
| Ingestion/CDC | snapshot/update/delete/duplicate/out-of-order/restart |
| dbt/core/mart | affected build + DQ/reconciliation + semantic impact |
| Semantic/BI | metric/filter/RLS/parity Superset/Power BI |
| Compose/service image | render/start/readiness/security/restart |
| Access/masking/secrets | positive/negative/rotation/audit |
| Backup/migration | restore/rollback/drill |
| Observability | rule syntax/unit/failure injection/routing |

## 4. GitHub Actions security

Minimal `permissions`, pin actions by commit SHA, OIDC over long-lived cloud keys when applicable, environment protection/manual approvals, untrusted fork secret isolation, no `pull_request_target` execution of untrusted code, dependency cache keys include lock hash, artifact retention bounded.

## 5. Release pipeline

Build component images/packages/docs/semantic/BI source artifacts once; generate SBOM/checksum/provenance; full tests; publish immutable artifacts; create release manifest; deploy to test-reference; smoke/reconcile/security/restore selected; approve; promote digests. Production deployment remains disabled until provider/environment ADR.

## 6. Database/data migrations

Migration jobs versioned, preflight backup, expand-contract, idempotency, compatibility, lock/timeout, rollback or forward-fix declared. Airflow/Superset/Lakekeeper/PostgreSQL metadata migrations treated separately from analytical dbt changes.

## 7. Failure policy

Flaky pass-after-retry visible; retry cap/reason/owner. Skip có issue+expiry. Critical security/DQ/contract failure không override bằng rerun. Optional profile failure blocks chính profile release, không unrelated core PR.

## 8. Evidence policy

Upload reports/manifests/checksums/redacted logs/aggregate metrics only; no raw rows, DB dumps, Kafka payloads, object store files, `.env`, secret or BI cache.

