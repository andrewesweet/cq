"""CLI integration tests for Python."""

from cq.cli import main
from tests.conftest import FIXTURES


def test_check_good_file():
    rc = main(["python", "check", "--files", str(FIXTURES / "good.py")])
    assert rc == 0


def test_check_bad_format():
    rc = main(["python", "check", "--files", str(FIXTURES / "bad_format.py")])
    assert rc == 1


def test_check_bad_lint():
    rc = main(["python", "check", "--files", str(FIXTURES / "bad_lint.py")])
    assert rc == 1


def test_check_bad_types():
    rc = main(["python", "check", "--files", str(FIXTURES / "bad_types.py")])
    assert rc == 1


def test_check_no_python_files():
    rc = main(["python", "check", "--files", str(FIXTURES / "good.sh")])
    assert rc == 0


def test_typecheck_good_file():
    rc = main(["python", "typecheck", "--files", str(FIXTURES / "good.py")])
    assert rc == 0


def test_typecheck_bad_types():
    rc = main(["python", "typecheck", "--files", str(FIXTURES / "bad_types.py")])
    assert rc == 1


def test_typecheck_no_python_files():
    rc = main(["python", "typecheck", "--files", str(FIXTURES / "good.sh")])
    assert rc == 0
