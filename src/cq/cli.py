"""CLI entry point: ``cq bash check`` / ``cq bash format``."""

from __future__ import annotations

import argparse
import sys

from cq.bash.checker import check as shellcheck_check
from cq.bash.common import collect_bash_files
from cq.bash.formatter import check as fmt_check
from cq.bash.formatter import fix as fmt_fix

# Exit codes
_OK = 0
_ISSUES = 1
_ERROR = 2


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cq", description="Code quality toolkit")
    sub = parser.add_subparsers(dest="language")

    bash = sub.add_parser("bash", help="Bash quality tools")
    bash_sub = bash.add_subparsers(dest="command")

    check = bash_sub.add_parser("check", help="Check formatting + lint")
    check.add_argument("--fix", action="store_true", help="Auto-fix formatting")
    check.add_argument("--files", nargs="+", default=None, help="Files to check")
    check.add_argument(
        "--exclude", nargs="+", default=None, help="Directories to exclude"
    )

    fmt = bash_sub.add_parser("format", help="Format bash files (shfmt -w)")
    fmt.add_argument("--files", nargs="+", default=None, help="Files to format")
    fmt.add_argument(
        "--exclude", nargs="+", default=None, help="Directories to exclude"
    )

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

    if args.fix:
        fmt_result = fmt_fix(files)
    else:
        fmt_result = fmt_check(files)

    if not fmt_result.ok:
        problems = True
        label = "shfmt fix" if args.fix else "shfmt"
        print(f"cq: {label} issues:", file=sys.stderr)
        print(fmt_result.stdout, end="")
        if fmt_result.stderr:
            print(fmt_result.stderr, file=sys.stderr, end="")

    lint_result = shellcheck_check(files)
    if not lint_result.ok:
        problems = True
        print("cq: shellcheck issues:", file=sys.stderr)
        print(lint_result.stdout, end="")
        if lint_result.stderr:
            print(lint_result.stderr, file=sys.stderr, end="")

    if problems:
        return _ISSUES

    print(f"cq: all {len(files)} file(s) passed")
    return _OK


def cli() -> None:
    """Entry point that calls ``sys.exit``."""
    sys.exit(main())


if __name__ == "__main__":
    cli()
