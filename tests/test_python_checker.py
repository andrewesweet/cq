"""Tests for ruff check wrapper."""

from cq.python.checker import check
from tests.conftest import FIXTURES


def test_check_passes_good_file():
    result = check([FIXTURES / "good.py"])
    assert result.ok


def test_check_fails_bad_lint():
    result = check([FIXTURES / "bad_lint.py"])
    assert not result.ok


def test_output_contains_ruff_code():
    result = check([FIXTURES / "bad_lint.py"])
    assert "F401" in result.stdout


def test_empty_file_list():
    result = check([])
    assert result.ok
