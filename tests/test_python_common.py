"""Tests for Python file discovery."""

from cq.python.common import collect_python_files
from tests.conftest import FIXTURES


def test_discovers_py_files(fixtures_dir):
    files = collect_python_files(fixtures_dir)
    names = {f.name for f in files}
    assert "good.py" in names
    assert "bad_format.py" in names
    assert "bad_lint.py" in names
    assert "bad_types.py" in names
    assert "not_bash.py" in names


def test_excludes_non_python(fixtures_dir):
    files = collect_python_files(fixtures_dir)
    names = {f.name for f in files}
    assert "good.sh" not in names
    assert "bad_format.sh" not in names
    assert "bad_lint.sh" not in names


def test_explicit_file_list_filters():
    files = collect_python_files(
        ".",
        files=[
            str(FIXTURES / "good.py"),
            str(FIXTURES / "good.sh"),
        ],
    )
    assert len(files) == 1
    assert files[0].name == "good.py"


def test_exclude_directories(fixtures_dir):
    tests_dir = fixtures_dir.parent
    files = collect_python_files(tests_dir, exclude=["fixtures"])
    names = {f.name for f in files}
    assert "good.py" not in names
    assert "bad_format.py" not in names
