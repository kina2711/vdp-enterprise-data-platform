# Network và Runtime Security

## 1. Trust zones

```mermaid
flowchart LR
    U["User / external API"] -->|TLS/auth| E["Edge UI/API"]
    E --> A["Application workloads"]
    A --> D["Restricted data services"]
    A --> O["Observability endpoints"]
    C["Privileged control"] --> A
    C --> D
    D -->|encrypted controlled backup| R["Recovery zone"]
```

Local Compose mô phỏng zone bằng networks/port bindings; không claim physical isolation.

## 2. Connection policy

| Source | Destination | Purpose | Default |
|---|---|---|---|
| Developer browser | Airflow/Superset/Grafana UIs | local use | loopback allow |
| Airflow/dbt | Trino/control DB | orchestration/transform | service identity allow |
| Debezium | MySQL binlog | selected CDC | dedicated read/replication allow |
| Connect sink | Kafka/Registry/Lakekeeper/object | event landing | scoped allow |
| Superset/Power BI gateway | semantic Trino endpoint | governed BI | allowlisted read only |
| BI | raw/object/MySQL/control DB | none | deny |
| Prometheus | metrics endpoints | scrape | allow metrics only |
| Internet | DB/Kafka/object admin | none | deny |

## 3. TLS/auth

Local isolated profile may use test certificates or explicitly documented relaxations. CI tests certificate path where possible. Production-reference requires TLS in transit, authenticated service-to-service, private endpoint/firewall and certificate rotation after provider ADR. Không claim encryption if compose test runs plain HTTP.

## 4. Runtime hardening

Non-root, drop capabilities, no privileged/docker socket, readonly filesystems where compatible, bounded temp, resource/PID limits, service account per workload, no host path outside project runtime, admin UI off/loopback, CORS/CSRF/auth configured for UIs.

## 5. Egress

Allowlist outbound APIs (Pancake/Ads etc.) by purpose. Timeouts/retries/rate limits; no arbitrary package download at runtime. Reverse ETL destination separated, idempotent and audited. Prometheus labels/logs không chứa direct identifier.

## 6. Security tests

Port exposure scan, anonymous/invalid credential, least-privilege positive/negative SQL, object bucket denial, Kafka ACL/schema permission, RLS/CLS/masking, expired secret, TLS validation, container privilege scan, egress failure and audit event coverage.

## 7. Vulnerability response

Inventory affected image/SBOM, exposure/exploitability, contain, patch/rebuild, regression, promote same artifact, verify and close. CVSS alone không quyết định priority nhưng unapproved critical internet-facing finding blocks release.

