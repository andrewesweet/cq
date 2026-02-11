"""File discovery for Python scripts."""

from __future__ import annotations

from pathlib import Path

from cq._util import is_python_file

_EXCLUDED_DIRS = frozenset({".git", "node_modules", ".venv", "__pycache__"})


def collect_python_files(
    root: str | Path,
    files: list[str | Path] | None = None,
    exclude: list[str] | None = None,
) -> list[Path]:
    """Return a sorted list of Python files.

    If *files* is given, filter it down to Python files only.  Otherwise walk
    *root* and discover every Python file, skipping common non-source dirs
    and any directories listed in *exclude*.
    """
    if files is not None:
        return sorted(Path(f) for f in files if is_python_file(f))

    root = Path(root)
    exclude_paths = [(root / e).resolve() for e in (exclude or ())]
    found: list[Path] = []
    for p in root.rglob("*"):
        if any(part in _EXCLUDED_DIRS for part in p.parts):
            continue
        if any(p.resolve().is_relative_to(ep) for ep in exclude_paths):
            continue
        if p.is_file() and is_python_file(p):
            found.append(p)
    return sorted(found)
