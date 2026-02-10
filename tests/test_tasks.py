"""Tests for Invoke task wiring."""

from unittest.mock import MagicMock

from invoke import Context

from tasks.bash import check, format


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
