# Contributing — Adding a New Language to cq

This guide walks through every layer required to add a new language to
**cq**. The Bash module is the reference implementation; every step below
links back to the concrete files you can copy and adapt.

See [CLAUDE.md](CLAUDE.md) for coding conventions (Google Shell Style,
formatting rules, tool versions).

## Prerequisites

- Python 3.9+
- [uv](https://docs.astral.sh/uv/) for dependency management
- The external tools your language needs (e.g. a formatter and a linter)

## At-a-glance checklist

> Replace `<lang>` with your language name (lowercase, e.g. `python`).

1. [Core module](#1-core-language-module) — `src/cq/<lang>/`
2. [CLI integration](#2-cli-integration) — `src/cq/cli.py`
3. [Invoke tasks](#3-invoke-tasks) — `tasks/<lang>.py`
4. [Tests](#4-tests) — `tests/`
5. [Claude Code plugin](#5-claude-code-plugin) — `plugins/cq-<lang>/`
6. [Marketplace manifest](#6-marketplace-manifest) — `.claude-plugin/marketplace.json`
7. [Reusable GitHub workflow](#7-reusable-github-workflow) — `.github/workflows/<lang>-quality.yml`
8. [CI self-check](#8-ci-self-check) — `.github/workflows/ci.yml`
9. [Tool configuration](#9-tool-configuration) — repo-root config files
10. [Verification](#10-verification)

---

## 1. Core language module

Create `src/cq/<lang>/` with four files, mirroring `src/cq/bash/`.

| File | Role | Reference |
|------|------|-----------|
| `__init__.py` | Module docstring | `src/cq/bash/__init__.py` |
| `common.py` | File discovery | `src/cq/bash/common.py` |
| `formatter.py` | Formatter wrapper | `src/cq/bash/formatter.py` |
| `checker.py` | Linter wrapper | `src/cq/bash/checker.py` |

### `__init__.py`

One-line docstring:

```python
"""<Lang> language module — formatting, linting, and static analysis."""
```

### `common.py` — file discovery

Expose a single public function:

```python
def collect_<lang>_files(
    root: str | Path,
    files: list[str | Path] | None = None,
    exclude: list[str] | None = None,
) -> list[Path]:
```

Behaviour:
- When `files` is provided, filter the list to files of your language.
- Otherwise walk `root`, skip `_EXCLUDED_DIRS` (`.git`, `node_modules`,
  `.venv`, `__pycache__`) and any directories in `exclude`, and return
  every matching file.
- Return a **sorted** list of `Path` objects.

You also need a file-type predicate. Add an `is_<lang>_file()` helper to
`src/cq/_util.py` following the `is_bash_file()` pattern — check
extensions first, fall back to shebang or other heuristics:

```python
def is_bash_file(path: str | Path) -> bool:
    p = Path(path)
    if p.suffix in (".sh", ".bash"):
        return True
    try:
        first_line = p.read_text(encoding="utf-8", errors="replace").split("\n", 1)[0]
        return "bash" in first_line and first_line.startswith("#!")
    except (OSError, UnicodeDecodeError):
        return False
```

### `formatter.py` — formatter wrapper

Expose two functions:

```python
def check(files: list[Path]) -> ToolResult:
    """Diff mode — ok=True when already formatted."""

def fix(files: list[Path]) -> ToolResult:
    """Write mode — format files in place."""
```

Use `run_tool()` from `src/cq/_util.py` to invoke the external tool.
Handle the empty-list case early by returning a passing `ToolResult`:

```python
if not files:
    return ToolResult(ok=True, stdout="", stderr="", returncode=0)
```

### `checker.py` — linter wrapper

Expose one function:

```python
def check(files: list[Path]) -> ToolResult:
    """Run the linter. ok=True when no issues found."""
```

Same empty-list guard as above.

### Shared utilities (`src/cq/_util.py`)

Two helpers are already provided for reuse:

- **`run_tool(cmd, cwd=None) -> ToolResult`** — runs an external
  command, captures output, never raises on non-zero exit.
- **`ToolResult`** — dataclass with `ok`, `stdout`, `stderr`,
  `returncode`.

---

## 2. CLI integration

Edit `src/cq/cli.py`.

### Add the subparser

Inside `_build_parser()`, add a block after the `bash` section:

```python
lang = sub.add_parser("<lang>", help="<Lang> quality tools")
lang_sub = lang.add_subparsers(dest="command")

lang_check = lang_sub.add_parser("check", help="Check formatting + lint")
lang_check.add_argument("--fix", action="store_true", help="Auto-fix formatting")
lang_check.add_argument("--files", nargs="+", default=None, help="Files to check")
lang_check.add_argument("--exclude", nargs="+", default=None, help="Directories to exclude")

lang_fmt = lang_sub.add_parser("format", help="Format <lang> files")
lang_fmt.add_argument("--files", nargs="+", default=None, help="Files to format")
lang_fmt.add_argument("--exclude", nargs="+", default=None, help="Directories to exclude")
```

### Add the handler

Add a `_<lang>(args)` function following the `_bash()` pattern, and wire
it into `main()`:

```python
if args.language == "<lang>":
    if args.command is None:
        parser.parse_args(["<lang>", "--help"])
        return _ERROR
    return _<lang>(args)
```

### Exit codes

Keep the same convention:

| Code | Meaning |
|------|---------|
| `0` | All checks pass |
| `1` | Issues found |
| `2` | Error (no files, tool missing, etc.) |

---

## 3. Invoke tasks

### Create `tasks/<lang>.py`

Mirror `tasks/bash.py`:

```python
"""Invoke tasks for <Lang> code quality."""

from invoke import task


@task(
    help={
        "fix": "Auto-fix formatting issues",
        "files": "Space-separated list of files to check",
    },
)
def check(c, fix=False, files=""):
    """Run formatter + linter on <Lang> files."""
    cmd = "cq <lang> check"
    if fix:
        cmd += " --fix"
    if files:
        cmd += f" --files {files}"
    c.run(cmd)


@task(help={"files": "Space-separated list of files to format"})
def format(c, files=""):
    """Format <Lang> files."""
    cmd = "cq <lang> format"
    if files:
        cmd += f" --files {files}"
    c.run(cmd)
```

### Register in `tasks/__init__.py`

```python
from tasks import <lang>

ns.add_collection(<lang>)
```

---

## 4. Tests

cq tests use **real tools, no mocking** (except Invoke task wiring).

### Fixture files — `tests/fixtures/`

Add at least three files:

| File | Purpose |
|------|---------|
| `good.<ext>` | Well-formatted, lint-clean |
| `bad_format.<ext>` | Formatter should flag |
| `bad_lint.<ext>` | Linter should flag |

### Test modules

Create these in `tests/`:

#### `test_<lang>_common.py` — file discovery

Test `collect_<lang>_files()`:
- Discovers files by extension / shebang under a directory
- Excludes non-`<lang>` files
- Handles explicit file lists
- Respects `--exclude` directories

#### `test_<lang>_formatter.py` — formatter

- Good file passes `check()`
- Bad-format file fails `check()`
- `fix()` formats in place (copy fixture to tmp, fix, verify)
- Empty file list returns `ok=True`

#### `test_<lang>_checker.py` — linter

- Good file passes
- Bad-lint file fails, output contains diagnostic info
- Empty file list returns `ok=True`

#### `test_<lang>_cli.py` — CLI integration

Test via `from cq.cli import main`:
- `main(["<lang>", "check", "--files", "good.<ext>"])` returns `0`
- Bad-format file returns `1`
- Bad-lint file returns `1`
- Non-`<lang>` file returns `0` (no files found)

#### Additions to existing test files

**`test_tasks.py`** — add tests for `tasks/<lang>.py`:

```python
from tasks.<lang> import check, format

def test_<lang>_check_calls_cq():
    c = _mock_context()
    check(c)
    c.run.assert_called_once_with("cq <lang> check")
```

**`test_hook.py`** — add tests verifying the post-write hook handles
`<lang>` files (runs lint on write, skips non-`<lang>` files).

**`test_plugin_structure.py`** — add tests for the new plugin:

- Symlink integrity for `<lang>-check` and `<lang>-review` skills
- Plugin manifest (`plugins/cq-<lang>/.claude-plugin/plugin.json`) exists
  and is valid
- Marketplace manifest lists the new plugin
- Plugin source directory exists
- No external symlinks inside the plugin
- `hooks.json` uses `${CLAUDE_PLUGIN_ROOT}`

---

## 5. Claude Code plugin

Create `plugins/cq-<lang>/` with this structure:

```
plugins/cq-<lang>/
├── .claude-plugin/
│   └── plugin.json
├── hooks/
│   └── hooks.json
├── scripts/
│   └── post_write.py
└── skills/
    ├── <lang>-check/
    │   └── SKILL.md
    └── <lang>-review/
        ├── SKILL.md
        └── checklist.md
```

### `.claude-plugin/plugin.json`

```json
{
  "name": "cq-<lang>",
  "version": "0.1.0",
  "description": "<Lang> code quality — <formatter> + <linter> via cq CLI. Provides /<lang>-check and /<lang>-review skills, plus auto-lint on write.",
  "author": {
    "name": "Your Name"
  },
  "repository": "https://github.com/andrewesweet/cq",
  "license": "MIT",
  "keywords": ["<lang>", "<linter>", "<formatter>", "linting", "formatting"]
}
```

### `hooks/hooks.json`

Use `${CLAUDE_PLUGIN_ROOT}` — **never** absolute paths:

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "python3 ${CLAUDE_PLUGIN_ROOT}/scripts/post_write.py",
            "async": true
          }
        ]
      }
    ]
  }
}
```

### `scripts/post_write.py`

Follow `plugins/cq-bash/scripts/post_write.py`. Key logic:

1. Read JSON event from stdin.
2. Skip if `tool_name` is not `Write` or `Edit`.
3. Skip if the file extension doesn't match your language.
4. Run `cq <lang> check --files <file_path>`.
5. Return `0` on pass, `2` on failure (print diagnostics to stderr).

### `skills/<lang>-check/SKILL.md`

```markdown
---
name: <lang>-check
description: Run cq <lang> check on files or the whole repo
disable-model-invocation: true
allowed-tools:
  - Bash(cq <lang>*)
---

# /<lang>-check

Run automated <Lang> quality checks (<formatter> + <linter>).

## Instructions

Run the following command:

\`\`\`bash
cq <lang> check $ARGUMENTS
\`\`\`

Report the output to the user. If checks fail, show the issues found.
```

Note: `disable-model-invocation: true` — this skill just runs a command.

### `skills/<lang>-review/SKILL.md`

```markdown
---
name: <lang>-review
description: Qualitative <Lang> code review across N categories
context: fork
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash(cq <lang>*)
---

# /<lang>-review

Perform a qualitative review of <Lang> files. Review the files specified
in `$ARGUMENTS` (or all matching files if none specified).

## Instructions

1. First, run `cq <lang> check` on the target files to get automated findings.
2. Then read each file and review against the checklist in `checklist.md` (in this skill's directory).
3. Report findings organized by category.
4. For each category, provide:
   - Status: PASS, WARN, or FAIL
   - Specific findings with file and line references
   - Suggested fixes where applicable
```

Note: `context: fork` — this skill creates a forked context for the review.

### `skills/<lang>-review/checklist.md`

Create a review checklist with categories relevant to your language
(style, security, anti-patterns, readability, etc.). See
`plugins/cq-bash/skills/bash-review/checklist.md` for the format.

### Wire into `.claude/`

Create symlinks from `.claude/` into the plugin:

```bash
# Skills
ln -s ../../plugins/cq-<lang>/skills/<lang>-check .claude/skills/<lang>-check
ln -s ../../plugins/cq-<lang>/skills/<lang>-review .claude/skills/<lang>-review

# Hook
ln -s ../../plugins/cq-<lang>/scripts/post_write.py .claude/hooks/post_write_<lang>.py
```

Update `.claude/settings.json`:

- Add `"Bash(cq <lang>*)"` to `permissions.allow`
- Add a `PostToolUse` hook entry for the new hook script:

```json
{
  "matcher": "Write|Edit",
  "hooks": [
    {
      "type": "command",
      "command": "python3 .claude/hooks/post_write_<lang>.py",
      "async": true
    }
  ]
}
```

---

## 6. Marketplace manifest

Edit `.claude-plugin/marketplace.json` and add an entry to the `plugins`
array:

```json
{
  "name": "cq-<lang>",
  "source": "./plugins/cq-<lang>",
  "description": "<Lang> code quality — <formatter> + <linter> via cq CLI"
}
```

External users install via:

```
/plugin marketplace add andrewesweet/cq
/plugin install cq-<lang>@cq
```

---

## 7. Reusable GitHub workflow

Create `.github/workflows/<lang>-quality.yml` following
`.github/workflows/bash-quality.yml`.

```yaml
name: <Lang> Quality

on:
  workflow_call:
    inputs:
      cq-ref:
        description: "Git ref of cq to use"
        required: false
        type: string
        default: main
      directory:
        description: "Directory to check"
        required: false
        type: string
        default: "."

jobs:
  <lang>-quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/checkout@v4
        with:
          repository: andrewesweet/cq
          ref: ${{ inputs.cq-ref }}
          path: .cq

      - uses: astral-sh/setup-uv@v7
        with:
          python-version: "3.12"

      # Install language-specific tools here, e.g.:
      # - uses: some-action/setup-<tool>@v1

      - name: Install cq
        run: uv pip install --system .cq/

      - name: Run <lang> quality checks
        run: cq <lang> check
        working-directory: ${{ inputs.directory }}
```

A consumer repo calls it with:

```yaml
jobs:
  quality:
    uses: andrewesweet/cq/.github/workflows/<lang>-quality.yml@main
```

---

## 8. CI self-check

Edit `.github/workflows/ci.yml` and add steps for the new language:

1. Install any language-specific tools (e.g. a `setup-*` action).
2. Add a self-check step:

```yaml
- name: Self-check <lang>
  run: uv run cq <lang> check --exclude tests/fixtures
```

---

## 9. Tool configuration

If your formatter or linter reads config from the repo root, add the
appropriate file(s). Examples from Bash:

| Tool | Config file |
|------|-------------|
| shfmt | `.editorconfig` (the `[*.sh]` section) |
| ShellCheck | `.shellcheckrc` |

Add a dedicated section to `.editorconfig` or create a new dotfile as
needed by your tools.

---

## 10. Verification

```bash
# Install / sync
uv sync

# Run the full test suite
uv run pytest -v

# Run the new quality checks
uv run cq <lang> check

# Verify Invoke wiring
uv run invoke <lang>.check
uv run invoke <lang>.format
```

Check that:
- All tests pass
- `cq <lang> check` finds your fixture files and reports issues correctly
- `cq <lang> check --fix` auto-fixes formatting
- The Claude Code skills (`/<lang>-check`, `/<lang>-review`) work
- Symlinks in `.claude/` resolve correctly
