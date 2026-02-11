"""Pyright type checking wrapper."""

from __future__ import annotations

from pathlib import Path

from cq._util import ToolResult, run_tool


def check(files: list[Path]) -> ToolResult:
    """Run ``pyright`` on *files*. ``ok=True`` when no type errors found."""
    if not files:
        return ToolResult(ok=True, stdout="", stderr="", returncode=0)
    return run_tool(["pyright"] + [str(f) for f in files])
