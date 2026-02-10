"""CLI integration tests."""

from tests.conftest import FIXTURES

from cq.cli import main


def test_check_good_file():
    rc = main(["bash", "check", "--files", str(FIXTURES / "good.sh")])
    assert rc == 0


def test_check_bad_format():
    rc = main(["bash", "check", "--files", str(FIXTURES / "bad_format.sh")])
    assert rc == 1


def test_check_bad_lint():
    rc = main(["bash", "check", "--files", str(FIXTURES / "bad_lint.sh")])
    assert rc == 1


def test_check_no_bash_files():
    rc = main(["bash", "check", "--files", str(FIXTURES / "not_bash.py")])
    assert rc == 0


def test_no_args():
    rc = main([])
    assert rc == 2
