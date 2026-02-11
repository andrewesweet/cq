#!/usr/bin/env python3
"""Claude Code PostToolUse hook — lint Python files after Write/Edit."""

import json
import subprocess
import sys


def main() -> int:
    """Check Python files on write and report issues."""
    try:
        event = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return 0

    tool_name = event.get("tool_name", "")
    if tool_name not in ("Write", "Edit"):
        return 0

    file_path = event.get("tool_input", {}).get("file_path", "")
    if not file_path:
        return 0

    if not file_path.endswith((".py", ".pyi", ".pyw")):
        return 0

    result = subprocess.run(  # noqa: S603
        ["cq", "python", "check", "--files", file_path],  # noqa: S607
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        output = result.stdout + result.stderr
        print(output, file=sys.stderr, end="")
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
