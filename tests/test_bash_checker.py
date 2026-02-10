"""Tests for shellcheck wrapper."""

from tests.conftest import FIXTURES

from cq.bash.checker import check


def test_check_passes_good_file():
    result = check([FIXTURES / "good.sh"])
    assert result.ok


def test_check_fails_bad_lint():
    result = check([FIXTURES / "bad_lint.sh"])
    assert not result.ok


def test_output_contains_shellcheck_code():
    result = check([FIXTURES / "bad_lint.sh"])
    assert "SC2164" in result.stdout


def test_empty_file_list():
    result = check([])
    assert result.ok
