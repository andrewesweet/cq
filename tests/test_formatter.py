"""Tests for shfmt wrapper."""

import shutil

from tests.conftest import FIXTURES

from cq.bash.formatter import check, fix


def test_check_passes_good_file():
    result = check([FIXTURES / "good.sh"])
    assert result.ok


def test_check_fails_bad_format():
    result = check([FIXTURES / "bad_format.sh"])
    assert not result.ok


def test_fix_formats_file(tmp_path):
    bad = tmp_path / "bad_format.sh"
    shutil.copy(FIXTURES / "bad_format.sh", bad)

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
