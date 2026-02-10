"""ShellCheck wrapper."""

from __future__ import annotations

from pathlib import Path

from cq._util import ToolResult, run_tool


def check(files: list[Path], severity: str = "warning") -> ToolResult:
    """Run ``shellcheck`` on *files*. ``ok=True`` when no issues found."""
    if not files:
        return ToolResult(ok=True, stdout="", stderr="", returncode=0)
    return run_tool(
        ["shellcheck", f"--severity={severity}", "--"] + [str(f) for f in files],
    )
