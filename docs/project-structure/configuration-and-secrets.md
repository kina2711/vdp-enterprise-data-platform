# Chiến lược configuration, environment và secrets

## 1. Phân loại

| Loại | Ví dụ | Nơi lưu | Commit |
|---|---|---|---|
| Static non-secret default | timezone, bucket logical name, retry cap | `config/default.yml` | Có |
| Environment overlay | local resource cap, CI endpoint alias | `config/environments/*.yml` | Có |
| Application config schema | allowed keys/types/range | `config/schemas/` | Có |
| Service config | Trino catalog template, Kafka policy | `infrastructure/<service>/` | Có, không secret |
| Secret reference | `VDP_MYSQL_PASSWORD_FILE` | `.env.example`/docs | Có tên biến, không value |
| Secret value | password/token/private key | local secret file/CI secret manager | Không |
| Runtime state | offset, checkpoint, metadata DB, object volume | named volumes/control store | Không |
| Generated evidence | test report/metrics summary | `poc/results` hoặc CI artifact | Chỉ summary đã redact |

## 2. Precedence

Từ thấp đến cao:

1. Typed application defaults.
2. `config/default.yml`.
3. `config/environments/<environment>.yml`.
4. Environment variables cho deploy-specific non-secret.
5. Secret file/secret manager reference.
6. CLI override chỉ cho ephemeral run; phải được log tên key, không log secret value.

Unknown key, wrong type hoặc missing required secret reference phải fail fast. Không silently fallback về password mẫu hoặc production-like default.

## 3. Naming convention

- Prefix environment variable: `VDP_`.
- Nested key: `VDP_<MODULE>_<KEY>`; ví dụ `VDP_INGESTION_MAX_RETRIES`.
- Secret file convention: hậu tố `_FILE` ưu tiên hơn inline secret.
- Logical endpoint dùng service DNS trong container, không hard-code localhost trong package.
- Timezone canonical: `Asia/Ho_Chi_Minh` cho business calendar; timestamps persisted có explicit timezone/UTC contract.

## 4. `.env.example`

Chỉ chứa placeholder vô hại và mô tả:

```dotenv
VDP_ENV=local
VDP_CONFIG_FILE=config/environments/local.yml
VDP_MYSQL_PASSWORD_FILE=.secrets/mysql_password
VDP_POSTGRES_PASSWORD_FILE=.secrets/postgres_password
VDP_OBJECT_STORE_SECRET_KEY_FILE=.secrets/object_store_secret_key
```

Không dùng value kiểu `admin123` có thể bị copy thành credential thật. `.env`, `.env.*.local`, `.secrets/`, certificate private keys và credential JSON phải bị ignore/secret-scan.

## 5. Environment separation

| Concern | Local | CI | Production-reference |
|---|---|---|---|
| Data | deterministic synthetic | tiny deterministic synthetic | synthetic-only project scope |
| Secret backend | ignored files/OS credential store | GitHub encrypted secrets/OIDC | external secrets manager |
| Host exposure | loopback/minimum ports | isolated runner network | private network/ingress policy |
| TLS | có thể relax trong isolated local | service test cert | mandatory |
| Reset | explicit allowed | ephemeral | prohibited without change control |
| Debug logging | bounded, no payload | test level | controlled/audited |

## 6. Config validation

- JSON Schema kiểm tra platform YAML.
- Pydantic/typed settings kiểm tra Python package config.
- `docker compose config` kiểm tra overlays.
- Trino/Airflow/Kafka/Prometheus config có syntax/smoke check riêng.
- CI matrix kiểm tra `local`, `ci`, `production-reference` không thiếu required keys và không chứa value giống secret.

## 7. Secret lifecycle

Create → distribute by approved store → use via workload identity/file → rotate → revoke → audit. Repository chỉ định logical secret name và owner. Không dump environment trong log; exception phải redact URI/password/token.

## 8. Dataset path deny policy

Source/test/Compose/notebook/CI bị cấm tham chiếu `VDP_Base/dataset`, path absolute legacy hoặc glob có thể tìm dataset. `scripts/data-guard/` thực thi static scan và runtime path assertion. Structural documents đã được sanitise là evidence riêng, không trở thành input runtime.
