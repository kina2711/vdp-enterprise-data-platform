"""Fail safely when a public Task entry point belongs to a future work package."""

from __future__ import annotations

import sys


def main(arguments: list[str]) -> int:
    if len(arguments) != 2:
        print("Usage: deferred_task.py <task> <work-package>", file=sys.stderr)
        return 2
    task_name, work_package = arguments
    print(
        f"Task '{task_name}' is unavailable until {work_package} passes DoR.",
        file=sys.stderr,
    )
    return 3


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
