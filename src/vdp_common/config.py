"""Typed, layered and secret-safe configuration loading for VDP.

This module is intentionally bounded. It may not contain business rules, connectors,
orchestration behavior or domain-specific I/O.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from copy import deepcopy
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator
from pydantic import BaseModel, ConfigDict, Field, SecretStr, ValidationError

JsonObject = dict[str, Any]

SUPPORTED_ENVIRONMENTS = frozenset({"local", "ci", "production-reference"})
SENSITIVE_KEY_PARTS = frozenset(
    {"authorization", "credential", "password", "secret", "token"}
)

_NON_SECRET_ENV_OVERRIDES: dict[str, tuple[str, ...]] = {
    "VDP_ENV": ("platform", "environment"),
    "VDP_TIMEZONE": ("platform", "timezone"),
    "VDP_LOG_LEVEL": ("logging", "level"),
    "VDP_LOG_FORMAT": ("logging", "format"),
    "VDP_RUNTIME_DIR": ("paths", "runtime_dir"),
}
_SECRET_ENV_OVERRIDES: dict[str, tuple[str, ...]] = {
    "VDP_MYSQL_PASSWORD": ("secrets", "mysql_password"),
    "VDP_POSTGRES_PASSWORD": ("secrets", "postgres_password"),
    "VDP_OBJECT_STORE_SECRET_KEY": ("secrets", "object_store_secret_key"),
}
_CONTROL_ENV_KEYS = frozenset({"VDP_CONFIG_FILE", "VDP_PROJECT_ROOT"})
_CLI_OVERRIDE_PATHS = frozenset(_NON_SECRET_ENV_OVERRIDES.values())


class ConfigError(RuntimeError):
    """Raised when configuration cannot be loaded safely and deterministically."""


class PlatformSection(BaseModel):
    """Repository identity and deployment context."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    name: str = Field(pattern=r"^vdp-enterprise-data-platform$")
    environment: str = Field(pattern=r"^(local|ci|production-reference)$")
    timezone: str = Field(pattern=r"^Asia/Ho_Chi_Minh$")
    synthetic_only: bool


class PathsSection(BaseModel):
    """Logical runtime paths; never points at the reference estate."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    runtime_dir: str = Field(min_length=1)


class LoggingSection(BaseModel):
    """Structured logging controls."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    level: str = Field(pattern=r"^(DEBUG|INFO|WARNING|ERROR|CRITICAL)$")
    format: str = Field(pattern=r"^(json|console)$")
    redact_keys: tuple[str, ...] = Field(min_length=1)


class SecretsSection(BaseModel):
    """Secret values remain wrapped and are never returned by summaries."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    mysql_password: SecretStr | None
    postgres_password: SecretStr | None
    object_store_secret_key: SecretStr | None


class Settings(BaseModel):
    """Validated top-level VDP repository settings."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    platform: PlatformSection
    paths: PathsSection
    logging: LoggingSection
    secrets: SecretsSection

    def safe_summary(self) -> JsonObject:
        """Return a serializable representation with all secret values redacted."""

        return redact_mapping(self.model_dump(mode="python"))


def redact_mapping(value: Mapping[str, Any]) -> JsonObject:
    """Recursively redact values whose key names indicate sensitive content."""

    redacted: JsonObject = {}
    for key, item in value.items():
        normalized_key = key.casefold()
        if any(part in normalized_key for part in SENSITIVE_KEY_PARTS):
            redacted[key] = "[REDACTED]" if item is not None else None
        elif isinstance(item, Mapping):
            redacted[key] = redact_mapping(item)
        elif isinstance(item, tuple):
            redacted[key] = list(item)
        else:
            redacted[key] = item
    return redacted


def _project_root(explicit_root: Path | None) -> Path:
    root = explicit_root if explicit_root is not None else Path(__file__).resolve().parents[2]
    root = root.resolve()
    if not (root / "pyproject.toml").is_file():
        raise ConfigError("Không xác định được repository root chứa pyproject.toml.")
    return root


def _read_yaml(path: Path) -> JsonObject:
    if not path.is_file():
        raise ConfigError(f"Không tìm thấy config file: {path}")
    try:
        content = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        raise ConfigError(f"Không thể đọc config YAML hợp lệ: {path}") from exc
    if not isinstance(content, dict) or not all(isinstance(key, str) for key in content):
        raise ConfigError(f"Config phải là YAML object với key dạng chuỗi: {path}")
    return content


def _deep_merge(base: Mapping[str, Any], overlay: Mapping[str, Any]) -> JsonObject:
    result = deepcopy(dict(base))
    for key, value in overlay.items():
        current = result.get(key)
        if isinstance(current, Mapping) and isinstance(value, Mapping):
            result[key] = _deep_merge(current, value)
        else:
            result[key] = deepcopy(value)
    return result


def _set_nested(target: JsonObject, path: tuple[str, ...], value: Any) -> None:
    cursor = target
    for key in path[:-1]:
        child = cursor.get(key)
        if not isinstance(child, dict):
            child = {}
            cursor[key] = child
        cursor = child
    cursor[path[-1]] = value


def _resolve_overlay(root: Path, raw_path: str) -> Path:
    candidate = Path(raw_path)
    if not candidate.is_absolute():
        candidate = root / candidate
    candidate = candidate.resolve()
    config_root = (root / "config").resolve()
    if not candidate.is_relative_to(config_root):
        raise ConfigError("Config overlay phải nằm bên trong thư mục config của repository.")
    return candidate


def _read_secret_file(raw_path: str) -> str:
    path = Path(raw_path).expanduser().resolve()
    if not path.is_file():
        raise ConfigError("Secret file được tham chiếu không tồn tại hoặc không phải file.")
    try:
        value = path.read_text(encoding="utf-8").rstrip("\r\n")
    except (OSError, UnicodeError) as exc:
        raise ConfigError("Không thể đọc secret file được tham chiếu.") from exc
    if not value:
        raise ConfigError("Secret file được tham chiếu không được rỗng.")
    return value


def _apply_environment_overrides(config: JsonObject, environ: Mapping[str, str]) -> None:
    known_keys = set(_NON_SECRET_ENV_OVERRIDES) | set(_SECRET_ENV_OVERRIDES) | set(
        _CONTROL_ENV_KEYS
    )
    known_keys |= {f"{key}_FILE" for key in _SECRET_ENV_OVERRIDES}
    unknown = sorted(key for key in environ if key.startswith("VDP_") and key not in known_keys)
    if unknown:
        raise ConfigError(f"Biến môi trường VDP không được hỗ trợ: {', '.join(unknown)}")

    for env_key, path in _NON_SECRET_ENV_OVERRIDES.items():
        if env_key in environ:
            _set_nested(config, path, environ[env_key])

    for env_key, path in _SECRET_ENV_OVERRIDES.items():
        file_key = f"{env_key}_FILE"
        has_direct = bool(environ.get(env_key))
        has_file = bool(environ.get(file_key))
        if has_direct and has_file:
            raise ConfigError(f"Chỉ được cấu hình một trong {env_key} hoặc {file_key}.")
        if has_file:
            _set_nested(config, path, _read_secret_file(environ[file_key]))
        elif has_direct:
            _set_nested(config, path, environ[env_key])


def _apply_cli_overrides(config: JsonObject, overrides: Mapping[str, Any]) -> None:
    for dotted_key, value in overrides.items():
        path = tuple(dotted_key.split("."))
        if path not in _CLI_OVERRIDE_PATHS:
            raise ConfigError(f"CLI override không được phép: {dotted_key}")
        _set_nested(config, path, value)


def _validate_json_schema(config: JsonObject, schema_path: Path) -> None:
    schema = _read_json_schema(schema_path)
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(config), key=lambda error: list(error.absolute_path))
    if not errors:
        return
    details = []
    for error in errors:
        location = ".".join(str(part) for part in error.absolute_path) or "<root>"
        details.append(f"{location}: {error.validator} validation failed")
    raise ConfigError("Config không đạt JSON Schema: " + "; ".join(details))


def _read_json_schema(path: Path) -> JsonObject:
    import json

    if not path.is_file():
        raise ConfigError(f"Không tìm thấy JSON Schema: {path}")
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ConfigError(f"JSON Schema không hợp lệ: {path}") from exc
    if not isinstance(schema, dict):
        raise ConfigError(f"JSON Schema phải là object: {path}")
    Draft202012Validator.check_schema(schema)
    return schema


def load_config(
    *,
    project_root: Path | None = None,
    environment: str | None = None,
    config_file: str | None = None,
    cli_overrides: Mapping[str, Any] | None = None,
    environ: Mapping[str, str] | None = None,
) -> Settings:
    """Load defaults, overlay, environment, secret-file and allowed CLI overrides."""

    root = _project_root(project_root)
    env = dict(os.environ if environ is None else environ)
    base = _read_yaml(root / "config" / "default.yml")

    selected_environment = environment or env.get("VDP_ENV")
    if selected_environment is None:
        platform = base.get("platform")
        selected_environment = (
            platform.get("environment") if isinstance(platform, Mapping) else None
        )
    if selected_environment not in SUPPORTED_ENVIRONMENTS:
        raise ConfigError("VDP_ENV phải là local, ci hoặc production-reference.")

    raw_overlay = config_file or env.get("VDP_CONFIG_FILE")
    if raw_overlay is None:
        raw_overlay = f"config/environments/{selected_environment}.yml"
    overlay = _read_yaml(_resolve_overlay(root, raw_overlay))

    merged = _deep_merge(base, overlay)
    _set_nested(merged, ("platform", "environment"), selected_environment)
    _apply_environment_overrides(merged, env)
    if cli_overrides:
        _apply_cli_overrides(merged, cli_overrides)

    _validate_json_schema(merged, root / "config" / "schemas" / "platform-config.schema.json")
    try:
        settings = Settings.model_validate(merged)
    except ValidationError as exc:
        locations = sorted(".".join(str(part) for part in item["loc"]) for item in exc.errors())
        raise ConfigError("Config không đạt typed validation tại: " + ", ".join(locations)) from exc
    if not settings.platform.synthetic_only:
        raise ConfigError("VDP repository runtime bắt buộc synthetic_only=true.")
    return settings
