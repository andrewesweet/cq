"""ruff check wrapper."""

from __future__ import annotations

from pathlib import Path

from cq._util import ToolResult, run_tool


def check(files: list[Path]) -> ToolResult:
    """Run ``ruff check`` on *files*. ``ok=True`` when no issues found."""
    if not files:
        return ToolResult(ok=True, stdout="", stderr="", returncode=0)
    return run_tool(["ruff", "check", "--"] + [str(f) for f in files])
