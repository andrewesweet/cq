"""Invoke tasks for Python code quality."""

from invoke import task  # type: ignore[attr-defined]


@task(
    help={
        "fix": "Auto-fix formatting issues (ruff format)",
        "files": "Space-separated list of files to check",
    },
)
def check(c, fix=False, files=""):
    """Run ruff format + ruff check + pyright on Python files."""
    cmd = "cq python check"
    if fix:
        cmd += " --fix"
    if files:
        cmd += f" --files {files}"
    c.run(cmd)


@task(help={"files": "Space-separated list of files to format"})
def format(c, files=""):  # noqa: A001
    """Format Python files with ruff."""
    cmd = "cq python format"
    if files:
        cmd += f" --files {files}"
    c.run(cmd)


@task(help={"files": "Space-separated list of files to type-check"})
def typecheck(c, files=""):
    """Type-check Python files with pyright."""
    cmd = "cq python typecheck"
    if files:
        cmd += f" --files {files}"
    c.run(cmd)
