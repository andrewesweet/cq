"""Tests for pyright type checking wrapper."""

from cq.python.type_checker import check
from tests.conftest import FIXTURES


def test_check_passes_good_file():
    result = check([FIXTURES / "good.py"])
    assert result.ok


def test_check_fails_bad_types():
    result = check([FIXTURES / "bad_types.py"])
    assert not result.ok


def test_output_contains_error():
    result = check([FIXTURES / "bad_types.py"])
    assert "error" in result.stdout


def test_empty_file_list():
    result = check([])
    assert result.ok
