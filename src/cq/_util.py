"""Cross-language infrastructure for running external tools."""

from __future__ import annotations

import subprocess
from dataclasses import dataclass
from pathlib import Path


@dataclass
class ToolResult:
    """Outcome of running an external tool."""

    ok: bool
    stdout: str
    stderr: str
    returncode: int


def run_tool(cmd: list[str], cwd: str | Path | None = None) -> ToolResult:
    """Run *cmd* and return a ``ToolResult``.

    Never raises on non-zero exit — the caller decides what exit codes mean.
    """
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)  # noqa: S603
    return ToolResult(
        ok=proc.returncode == 0,
        stdout=proc.stdout,
        stderr=proc.stderr,
        returncode=proc.returncode,
    )


def is_python_file(path: str | Path) -> bool:
    """Return ``True`` if *path* looks like a Python file.

    Checks the extension (``.py`` / ``.pyi`` / ``.pyw``) first, then falls back to
    reading the first line for a ``#!/…python`` shebang.
    """
    p = Path(path)
    if p.suffix in (".py", ".pyi", ".pyw"):
        return True
    try:
        first_line = p.read_text(encoding="utf-8", errors="replace").split("\n", 1)[0]
        return "python" in first_line and first_line.startswith("#!")
    except (OSError, UnicodeDecodeError):
        return False


def is_bash_file(path: str | Path) -> bool:
    """Return ``True`` if *path* looks like a Bash script.

    Checks the extension (``.sh`` / ``.bash``) first, then falls back to
    reading the first line for a ``#!/…bash`` shebang.
    """
    p = Path(path)
    if p.suffix in (".sh", ".bash"):
        return True
    try:
        first_line = p.read_text(encoding="utf-8", errors="replace").split("\n", 1)[0]
        return "bash" in first_line and first_line.startswith("#!")
    except (OSError, UnicodeDecodeError):
        return False
