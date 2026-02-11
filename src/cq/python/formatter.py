"""ruff format wrapper — check and fix formatting."""

from __future__ import annotations

from pathlib import Path

from cq._util import ToolResult, run_tool


def check(files: list[Path]) -> ToolResult:
    """Run ``ruff format --check``. ``ok=True`` when already formatted."""
    if not files:
        return ToolResult(ok=True, stdout="", stderr="", returncode=0)
    return run_tool(["ruff", "format", "--check", "--"] + [str(f) for f in files])


def fix(files: list[Path]) -> ToolResult:
    """Run ``ruff format`` (write mode). Formats files in place."""
    if not files:
        return ToolResult(ok=True, stdout="", stderr="", returncode=0)
    return run_tool(["ruff", "format", "--"] + [str(f) for f in files])
