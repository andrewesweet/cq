"""CLI entry point: ``cq <language> check`` / ``cq <language> format``."""

from __future__ import annotations

import argparse
import sys

from cq._util import ToolResult
from cq.bash.checker import check as shellcheck_check
from cq.bash.common import collect_bash_files
from cq.bash.formatter import check as fmt_check
from cq.bash.formatter import fix as fmt_fix
from cq.python.checker import check as ruff_check
from cq.python.common import collect_python_files
from cq.python.formatter import check as python_fmt_check
from cq.python.formatter import fix as python_fmt_fix
from cq.python.type_checker import check as pyright_check

# Exit codes
_OK = 0
_ISSUES = 1
_ERROR = 2


def _report_issues(label: str, result: ToolResult) -> None:
    """Print tool output to stderr/stdout for a failed tool run."""
    print(f"cq: {label} issues:", file=sys.stderr)
    print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, file=sys.stderr, end="")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cq", description="Code quality toolkit")
    sub = parser.add_subparsers(dest="language")

    bash = sub.add_parser("bash", help="Bash quality tools")
    bash_sub = bash.add_subparsers(dest="command")

    check = bash_sub.add_parser("check", help="Check formatting + lint")
    check.add_argument("--fix", action="store_true", help="Auto-fix formatting")
    check.add_argument("--files", nargs="+", default=None, help="Files to check")
    check.add_argument("--exclude", nargs="+", default=None, help="Directories to exclude")

    fmt = bash_sub.add_parser("format", help="Format bash files (shfmt -w)")
    fmt.add_argument("--files", nargs="+", default=None, help="Files to format")
    fmt.add_argument("--exclude", nargs="+", default=None, help="Directories to exclude")

    python = sub.add_parser("python", help="Python quality tools")
    python_sub = python.add_subparsers(dest="command")

    py_check = python_sub.add_parser("check", help="Check formatting + lint")
    py_check.add_argument("--fix", action="store_true", help="Auto-fix formatting")
    py_check.add_argument("--files", nargs="+", default=None, help="Files to check")
    py_check.add_argument("--exclude", nargs="+", default=None, help="Directories to exclude")

    py_fmt = python_sub.add_parser("format", help="Format Python files (ruff format)")
    py_fmt.add_argument("--files", nargs="+", default=None, help="Files to format")
    py_fmt.add_argument("--exclude", nargs="+", default=None, help="Directories to exclude")

    py_typecheck = python_sub.add_parser("typecheck", help="Type-check Python files (pyright)")
    py_typecheck.add_argument("--files", nargs="+", default=None, help="Files to check")
    py_typecheck.add_argument("--exclude", nargs="+", default=None, help="Directories to exclude")

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the CLI and return an exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.language is None:
        parser.print_help()
        return _ERROR

    if args.language == "bash":
        if args.command is None:
            parser.parse_args(["bash", "--help"])
            return _ERROR
        return _bash(args)

    if args.language == "python":
        if args.command is None:
            parser.parse_args(["python", "--help"])
            return _ERROR
        return _python(args)

    return _ERROR


def _bash(args: argparse.Namespace) -> int:
    files = collect_bash_files(".", files=args.files, exclude=args.exclude)

    if not files:
        print("cq: no bash files found")
        return _OK

    if args.command == "format":
        result = fmt_fix(files)
        if not result.ok:
            print(result.stderr, file=sys.stderr, end="")
            return _ERROR
        print(f"cq: formatted {len(files)} file(s)")
        return _OK

    # command == "check"
    problems = False

    fmt_result = fmt_fix(files) if args.fix else fmt_check(files)

    if not fmt_result.ok:
        problems = True
        _report_issues("shfmt fix" if args.fix else "shfmt", fmt_result)

    lint_result = shellcheck_check(files)
    if not lint_result.ok:
        problems = True
        _report_issues("shellcheck", lint_result)

    if problems:
        return _ISSUES

    print(f"cq: all {len(files)} file(s) passed")
    return _OK


def _python(args: argparse.Namespace) -> int:
    files = collect_python_files(".", files=args.files, exclude=args.exclude)

    if not files:
        print("cq: no python files found")
        return _OK

    if args.command == "format":
        result = python_fmt_fix(files)
        if not result.ok:
            print(result.stderr, file=sys.stderr, end="")
            return _ERROR
        print(f"cq: formatted {len(files)} file(s)")
        return _OK

    if args.command == "typecheck":
        result = pyright_check(files)
        if not result.ok:
            _report_issues("pyright", result)
            return _ISSUES
        print(f"cq: all {len(files)} file(s) passed type check")
        return _OK

    # command == "check"
    problems = False

    fmt_result = python_fmt_fix(files) if args.fix else python_fmt_check(files)

    if not fmt_result.ok:
        problems = True
        _report_issues("ruff format fix" if args.fix else "ruff format", fmt_result)

    lint_result = ruff_check(files)
    if not lint_result.ok:
        problems = True
        _report_issues("ruff check", lint_result)

    type_result = pyright_check(files)
    if not type_result.ok:
        problems = True
        _report_issues("pyright", type_result)

    if problems:
        return _ISSUES

    print(f"cq: all {len(files)} file(s) passed")
    return _OK


def cli() -> None:
    """Entry point that calls ``sys.exit``."""
    sys.exit(main())


if __name__ == "__main__":
    cli()
