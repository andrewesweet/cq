"""Tests for ruff format wrapper."""

import shutil

from cq.python.formatter import check, fix
from tests.conftest import FIXTURES


def test_check_passes_good_file():
    result = check([FIXTURES / "good.py"])
    assert result.ok


def test_check_fails_bad_format():
    result = check([FIXTURES / "bad_format.py"])
    assert not result.ok


def test_fix_formats_file(tmp_path):
    bad = tmp_path / "bad_format.py"
    shutil.copy(FIXTURES / "bad_format.py", bad)

    # File starts out badly formatted
    assert not check([bad]).ok

    # Fix it
    result = fix([bad])
    assert result.ok

    # Now it passes
    assert check([bad]).ok


def test_empty_file_list():
    result = check([])
    assert result.ok
