"""Properly formatted but has lint issues."""

import os


def run_code(code: str) -> None:
    """Execute arbitrary code (security issue)."""
    eval(code)
