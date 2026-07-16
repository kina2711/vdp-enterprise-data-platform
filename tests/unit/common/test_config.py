from __future__ import annotations

import shutil
from pathlib import Path

import pytest
import yaml

from vdp_common.config import ConfigError, load_config, redact_mapping


@pytest.fixture
def isolated_project(tmp_path: Path) -> Path:
    source_root = Path(__file__).resolve().parents[3]
    shutil.copytree(source_root / "config", tmp_path / "config")
    (tmp_path / "pyproject.toml").write_text("[project]\nname='test'\n", encoding="utf-8")
    return tmp_path


def test_loads_default_and_local_overlay(isolated_project: Path) -> None:
    settings = load_config(project_root=isolated_project, environment="local", environ={})

    assert settings.platform.name == "vdp-enterprise-data-platform"
    assert settings.platform.environment == "local"
    assert settings.platform.synthetic_only is True
    assert settings.logging.level == "DEBUG"
    assert settings.logging.format == "console"


def test_environment_and_cli_precedence(isolated_project: Path) -> None:
    settings = load_config(
        project_root=isolated_project,
        environment="ci",
        environ={"VDP_LOG_LEVEL": "WARNING", "VDP_RUNTIME_DIR": ".runtime/from-env"},
        cli_overrides={"logging.level": "ERROR"},
    )

    assert settings.platform.environment == "ci"
    assert settings.logging.level == "ERROR"
    assert settings.paths.runtime_dir == ".runtime/from-env"


def test_secret_file_is_loaded_and_summary_is_redacted(
    isolated_project: Path, tmp_path: Path
) -> None:
    secret_value = "unit-test-secret-value"
    secret_file = tmp_path / "mysql-secret"
    secret_file.write_text(secret_value + "\n", encoding="utf-8")

    settings = load_config(
        project_root=isolated_project,
        environment="ci",
        environ={"VDP_MYSQL_PASSWORD_FILE": str(secret_file)},
    )

    assert settings.secrets.mysql_password is not None
    assert settings.secrets.mysql_password.get_secret_value() == secret_value
    assert settings.safe_summary()["secrets"] == "[REDACTED]"
    assert secret_value not in str(settings.safe_summary())


def test_direct_and_file_secret_conflict_fails_without_leaking_value(
    isolated_project: Path, tmp_path: Path
) -> None:
    secret_value = "must-never-appear"
    secret_file = tmp_path / "mysql-secret"
    secret_file.write_text("file-secret", encoding="utf-8")

    with pytest.raises(ConfigError) as error:
        load_config(
            project_root=isolated_project,
            environment="ci",
            environ={
                "VDP_MYSQL_PASSWORD": secret_value,
                "VDP_MYSQL_PASSWORD_FILE": str(secret_file),
            },
        )

    assert secret_value not in str(error.value)
    assert "VDP_MYSQL_PASSWORD_FILE" in str(error.value)


def test_unknown_vdp_environment_variable_fails(isolated_project: Path) -> None:
    with pytest.raises(ConfigError, match="không được hỗ trợ"):
        load_config(
            project_root=isolated_project,
            environment="ci",
            environ={"VDP_UNKNOWN_SETTING": "value"},
        )


def test_project_root_control_variable_does_not_change_runtime_config(
    isolated_project: Path,
) -> None:
    settings = load_config(
        project_root=isolated_project,
        environment="ci",
        environ={"VDP_PROJECT_ROOT": "C:/reference-only-context"},
    )

    assert settings.platform.environment == "ci"


def test_unknown_config_key_fails_json_schema(isolated_project: Path) -> None:
    overlay_path = isolated_project / "config" / "environments" / "invalid.yml"
    overlay_path.write_text("platform:\n  unexpected: true\n", encoding="utf-8")

    with pytest.raises(ConfigError, match="JSON Schema"):
        load_config(
            project_root=isolated_project,
            environment="ci",
            config_file="config/environments/invalid.yml",
            environ={},
        )


def test_synthetic_only_cannot_be_disabled(isolated_project: Path) -> None:
    overlay_path = isolated_project / "config" / "environments" / "unsafe.yml"
    overlay_path.write_text("platform:\n  synthetic_only: false\n", encoding="utf-8")

    with pytest.raises(ConfigError, match="JSON Schema"):
        load_config(
            project_root=isolated_project,
            environment="ci",
            config_file="config/environments/unsafe.yml",
            environ={},
        )


def test_overlay_outside_repository_config_is_rejected(
    isolated_project: Path, tmp_path: Path
) -> None:
    outside = tmp_path / "outside.yml"
    outside.write_text("platform: {}\n", encoding="utf-8")

    with pytest.raises(ConfigError, match="bên trong thư mục config"):
        load_config(
            project_root=isolated_project,
            environment="ci",
            config_file=str(outside),
            environ={},
        )


def test_invalid_environment_and_cli_override_are_rejected(isolated_project: Path) -> None:
    with pytest.raises(ConfigError, match="VDP_ENV"):
        load_config(project_root=isolated_project, environment="staging", environ={})

    with pytest.raises(ConfigError, match="CLI override"):
        load_config(
            project_root=isolated_project,
            environment="ci",
            cli_overrides={"secrets.mysql_password": "unsafe"},
            environ={},
        )


def test_redact_mapping_handles_nested_values() -> None:
    redacted = redact_mapping(
        {
            "safe": {"value": 1},
            "api_token": "hidden",
            "nested": {"password": "hidden", "roles": ("reader",)},
        }
    )

    assert redacted == {
        "safe": {"value": 1},
        "api_token": "[REDACTED]",
        "nested": {"password": "[REDACTED]", "roles": ["reader"]},
    }


def test_all_versioned_environment_files_are_yaml_objects(isolated_project: Path) -> None:
    for path in (isolated_project / "config" / "environments").glob("*.yml"):
        assert isinstance(yaml.safe_load(path.read_text(encoding="utf-8")), dict)
