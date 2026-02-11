"""Invoke tasks for Bash code quality."""

from invoke import task  # type: ignore[attr-defined]


@task(
    help={
        "fix": "Auto-fix formatting issues (shfmt -w)",
        "files": "Space-separated list of files to check",
    },
)
def check(c, fix=False, files=""):
    """Run shfmt + shellcheck on Bash files."""
    cmd = "cq bash check"
    if fix:
        cmd += " --fix"
    if files:
        cmd += f" --files {files}"
    c.run(cmd)


@task(help={"files": "Space-separated list of files to format"})
def format(c, files=""):  # noqa: A001
    """Format Bash files with shfmt."""
    cmd = "cq bash format"
    if files:
        cmd += f" --files {files}"
    c.run(cmd)
