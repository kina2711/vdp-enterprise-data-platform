# Tiêu chuẩn Container Image

## 1. Build rules

- Pin base image by immutable digest after compatibility POC; never `latest`.
- Multi-stage build; minimal runtime packages; no compilers/package managers if not needed.
- Run non-root with fixed UID/GID where supported; readonly root filesystem/temp volumes.
- Explicit entrypoint, health command, signal handling and graceful shutdown.
- No secret, dataset, `.env`, Git history, test output, cache or local credential in context/layer.
- Dependencies locked with hashes; plugin/provider installed at build time, không download vào running container.

## 2. Image taxonomy

Prefer upstream pinned images for stateful products; custom images only for Airflow providers/project package, dbt runner, ingestion/generator and utility/migration jobs. Không rebuild MySQL/Kafka/Trino image chỉ để copy config nếu mount/read-only config đủ.

## 3. Supply-chain controls

Build manifest, SBOM, vulnerability/license scan, secret scan, provenance/attestation when toolchain exists, digest record. Critical/high vulnerability policy dựa exploitability/exposure/fix; waiver time-bound with compensating control.

## 4. Tag/version convention

`<component>:<semver>-<short_commit>` for human reference; deployment pins digest. Release manifest maps logical component/version → digest/SBOM/config schema. Rollback uses previous digest, không mutable tag.

## 5. Runtime hardening

Drop capabilities, no privileged/container socket, resource/PID limits, seccomp/default profiles, read-only config, dedicated service identity, minimal network, TLS/auth where environment requires. Debug shell/image separate and not deployed by default.

## 6. Upgrade policy

Read release/security/compatibility notes; test metadata/schema migration; backup/restore; staged upgrade; connector/catalog/table format compatibility; rollback feasibility. PostgreSQL/Airflow/Lakekeeper migrations may be forward-only, nên snapshot/restore plan phải có trước.

## 7. Acceptance

Reproducible build, digest stable for same inputs where feasible, SBOM present, no critical unapproved finding, non-root/healthcheck, image start smoke, no forbidden files/secrets và compatibility matrix pass.

