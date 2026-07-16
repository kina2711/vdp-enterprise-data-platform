"""Read-only WP-011 developer-toolchain diagnostics."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Check:
    name: str
    required: bool
    passed: bool
    detail: str


def _command_check(name: str, command: list[str], *, required: bool) -> Check:
    executable = shutil.which(command[0])
    if executable is None:
        return Check(name, required, False, "not found")
    result = subprocess.run(
        command,
        capture_output=True,
        check=False,
        encoding="utf-8",
        errors="replace",
        timeout=15,
    )
    output = (result.stdout or result.stderr).strip().splitlines()
    detail = output[0] if output else f"exit={result.returncode}"
    return Check(name, required, result.returncode == 0, detail)


def collect_checks() -> list[Check]:
    """Collect diagnostics without printing environment variables or credentials."""

    python_ok = sys.version_info[:2] == (3, 12)
    checks = [
        Check("python", True, python_ok, sys.version.split()[0]),
        _command_check("uv", ["uv", "--version"], required=True),
        _command_check("task", ["task", "--version"], required=True),
        _command_check("git", ["git", "--version"], required=True),
        _command_check("docker", ["docker", "--version"], required=False),
    ]
    return checks


def main() -> int:
    checks = collect_checks()
    print(json.dumps([asdict(check) for check in checks], ensure_ascii=False, indent=2))
    failed_required = [check.name for check in checks if check.required and not check.passed]
    if failed_required:
        print(f"Required toolchain check failed: {', '.join(failed_required)}", file=sys.stderr)
        return 1
    print("WP-011 toolchain doctor passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
