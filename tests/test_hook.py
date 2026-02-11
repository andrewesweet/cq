"""Tests for the Claude Code post_write hook."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from tests.conftest import FIXTURES

HOOK = str(Path(__file__).resolve().parent.parent / ".claude" / "hooks" / "post_write.py")
PYTHON_HOOK = str(Path(__file__).resolve().parent.parent / ".claude" / "hooks" / "post_write_python.py")


def _run_hook(event: dict | str) -> subprocess.CompletedProcess:
    payload = json.dumps(event) if isinstance(event, dict) else event
    return subprocess.run(  # noqa: S603
        [sys.executable, HOOK],
        input=payload,
        capture_output=True,
        text=True,
    )


def test_good_sh_passes():
    event = {
        "tool_name": "Write",
        "tool_input": {"file_path": str(FIXTURES / "good.sh")},
    }
    result = _run_hook(event)
    assert result.returncode == 0


def test_bad_sh_fails():
    event = {
        "tool_name": "Write",
        "tool_input": {"file_path": str(FIXTURES / "bad_lint.sh")},
    }
    result = _run_hook(event)
    assert result.returncode == 2
    assert result.stderr  # should contain error output


def test_non_bash_skipped():
    event = {
        "tool_name": "Write",
        "tool_input": {"file_path": str(FIXTURES / "not_bash.py")},
    }
    result = _run_hook(event)
    assert result.returncode == 0


def test_invalid_json_graceful():
    result = _run_hook("not json at all {{{")
    assert result.returncode == 0


def test_empty_json_graceful():
    result = _run_hook({})
    assert result.returncode == 0


def _run_python_hook(event: dict | str) -> subprocess.CompletedProcess:
    payload = json.dumps(event) if isinstance(event, dict) else event
    return subprocess.run(  # noqa: S603
        [sys.executable, PYTHON_HOOK],
        input=payload,
        capture_output=True,
        text=True,
    )


def test_python_good_py_passes():
    event = {
        "tool_name": "Write",
        "tool_input": {"file_path": str(FIXTURES / "good.py")},
    }
    result = _run_python_hook(event)
    assert result.returncode == 0


def test_python_bad_lint_fails():
    event = {
        "tool_name": "Write",
        "tool_input": {"file_path": str(FIXTURES / "bad_lint.py")},
    }
    result = _run_python_hook(event)
    assert result.returncode == 2
    assert result.stderr


def test_python_non_python_skipped():
    event = {
        "tool_name": "Write",
        "tool_input": {"file_path": str(FIXTURES / "good.sh")},
    }
    result = _run_python_hook(event)
    assert result.returncode == 0
