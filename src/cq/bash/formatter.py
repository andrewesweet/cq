"""shfmt wrapper — check and fix formatting."""

from __future__ import annotations

from pathlib import Path

from cq._util import ToolResult, run_tool


def check(files: list[Path]) -> ToolResult:
    """Run ``shfmt -d`` (diff mode). ``ok=True`` when already formatted."""
    if not files:
        return ToolResult(ok=True, stdout="", stderr="", returncode=0)
    return run_tool(["shfmt", "-d", "--"] + [str(f) for f in files])


def fix(files: list[Path]) -> ToolResult:
    """Run ``shfmt -w`` (write mode). Formats files in place."""
    if not files:
        return ToolResult(ok=True, stdout="", stderr="", returncode=0)
    return run_tool(["shfmt", "-w", "--"] + [str(f) for f in files])
