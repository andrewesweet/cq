"""Tests for Invoke task wiring."""

from unittest.mock import MagicMock

from invoke import Context  # type: ignore[attr-defined]

from tasks.bash import check, format  # noqa: A004
from tasks.python import check as python_check
from tasks.python import format as python_format
from tasks.python import typecheck as python_typecheck


def _mock_context():
    """Return a MagicMock that passes Invoke's isinstance(ctx, Context) check."""
    return MagicMock(spec=Context)


def test_check_calls_cq():
    c = _mock_context()
    check(c)
    c.run.assert_called_once_with("cq bash check")


def test_check_with_fix():
    c = _mock_context()
    check(c, fix=True)
    c.run.assert_called_once_with("cq bash check --fix")


def test_check_with_files():
    c = _mock_context()
    check(c, files="a.sh b.sh")
    c.run.assert_called_once_with("cq bash check --files a.sh b.sh")


def test_format_calls_cq():
    c = _mock_context()
    format(c)
    c.run.assert_called_once_with("cq bash format")


def test_format_with_files():
    c = _mock_context()
    format(c, files="a.sh")
    c.run.assert_called_once_with("cq bash format --files a.sh")


def test_python_check_calls_cq():
    c = _mock_context()
    python_check(c)
    c.run.assert_called_once_with("cq python check")


def test_python_check_with_fix():
    c = _mock_context()
    python_check(c, fix=True)
    c.run.assert_called_once_with("cq python check --fix")


def test_python_check_with_files():
    c = _mock_context()
    python_check(c, files="a.py b.py")
    c.run.assert_called_once_with("cq python check --files a.py b.py")


def test_python_format_calls_cq():
    c = _mock_context()
    python_format(c)
    c.run.assert_called_once_with("cq python format")


def test_python_format_with_files():
    c = _mock_context()
    python_format(c, files="a.py")
    c.run.assert_called_once_with("cq python format --files a.py")


def test_python_typecheck_calls_cq():
    c = _mock_context()
    python_typecheck(c)
    c.run.assert_called_once_with("cq python typecheck")


def test_python_typecheck_with_files():
    c = _mock_context()
    python_typecheck(c, files="a.py b.py")
    c.run.assert_called_once_with("cq python typecheck --files a.py b.py")
