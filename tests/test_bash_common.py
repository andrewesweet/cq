"""Tests for bash file discovery."""

from tests.conftest import FIXTURES

from cq.bash.common import collect_bash_files


def test_discovers_sh_files(fixtures_dir):
    files = collect_bash_files(fixtures_dir)
    names = {f.name for f in files}
    assert "good.sh" in names
    assert "bad_format.sh" in names
    assert "bad_lint.sh" in names


def test_excludes_non_bash(fixtures_dir):
    files = collect_bash_files(fixtures_dir)
    names = {f.name for f in files}
    assert "not_bash.py" not in names


def test_explicit_file_list_filters():
    files = collect_bash_files(
        ".",
        files=[
            str(FIXTURES / "good.sh"),
            str(FIXTURES / "not_bash.py"),
        ],
    )
    assert len(files) == 1
    assert files[0].name == "good.sh"


def test_exclude_directories(fixtures_dir):
    tests_dir = fixtures_dir.parent
    files = collect_bash_files(tests_dir, exclude=["fixtures"])
    assert files == []
