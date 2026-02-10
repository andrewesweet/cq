"""File discovery for Bash scripts."""

from __future__ import annotations

from pathlib import Path

from cq._util import is_bash_file

_EXCLUDED_DIRS = frozenset({".git", "node_modules", ".venv", "__pycache__"})


def collect_bash_files(
    root: str | Path,
    files: list[str | Path] | None = None,
) -> list[Path]:
    """Return a sorted list of Bash files.

    If *files* is given, filter it down to Bash files only.  Otherwise walk
    *root* and discover every Bash file, skipping common non-source dirs.
    """
    if files is not None:
        return sorted(Path(f) for f in files if is_bash_file(f))

    root = Path(root)
    found: list[Path] = []
    for p in root.rglob("*"):
        if any(part in _EXCLUDED_DIRS for part in p.parts):
            continue
        if p.is_file() and is_bash_file(p):
            found.append(p)
    return sorted(found)
