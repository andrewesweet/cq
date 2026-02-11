# cq

Opinionated code quality toolkit. Currently supports **Bash** and **Python** with language-specific formatting, linting, and static analysis.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/) — `curl -LsSf https://astral.sh/uv/install.sh | sh`
- [shfmt](https://github.com/mvdan/sh) — `go install mvdan.cc/sh/v3/cmd/shfmt@latest`
- [ShellCheck](https://www.shellcheck.net/) — `apt install shellcheck` or [download](https://github.com/koalaman/shellcheck/releases)
- [ruff](https://docs.astral.sh/ruff/installation/) — `uv tool install ruff`
- [pyright](https://github.com/microsoft/pyright) — `uv tool install pyright`

## Install

```bash
uv tool install git+https://github.com/andrewesweet/cq.git
```

This installs the `cq` CLI to `~/.local/bin`. Requires [uv](https://docs.astral.sh/uv/getting-started/installation/).

## Development Setup

```bash
uv sync
```

This creates a `.venv`, installs the project in editable mode, and installs dev dependencies.

## Usage

### Bash

```bash
# Check formatting + lint on all bash files
cq bash check

# Check specific files
cq bash check --files script.sh lib.sh

# Auto-fix formatting, then lint
cq bash check --fix

# Format only (shfmt -w)
cq bash format
```

### Python

```bash
# Check formatting + lint + type check on all Python files
cq python check

# Check specific files
cq python check --files main.py utils.py

# Auto-fix formatting, then lint + type check
cq python check --fix

# Format only (ruff format)
cq python format

# Type check only (pyright)
cq python typecheck
```

### Invoke Tasks

```bash
# Bash
invoke bash.check
invoke bash.check --fix
invoke bash.format

# Python
invoke python.check
invoke python.check --fix
invoke python.format
invoke python.typecheck
```

## Pre-commit

cq ships a local pre-commit hook. After installing cq:

```bash
uvx pre-commit install
```

Staged `.sh` and `.py` files will be checked on every commit.

## VS Code

Install the recommended extensions when prompted (or run "Extensions: Show Recommended Extensions"):

- **Bash IDE** (`mads-hartmann.bash-ide-vscode`)
- **ShellCheck** (`timonwong.shellcheck`)
- **shfmt** (`mkhl.shfmt`)
- **Ruff** (`charliermarsh.ruff`)
- **Pylance** (`ms-python.vscode-pylance`)

Format-on-save is configured in `.vscode/settings.json`.

## GitHub Actions

### CI for this repo

Push or PR to `main` triggers `.github/workflows/ci.yml` (tests + self-check).

### Reusable workflow for other repos

```yaml
jobs:
  bash-quality:
    uses: andrewesweet/cq/.github/workflows/bash-quality.yml@main
```

Optionally pass `cq-ref` and `directory` inputs.

## Claude Code

- `/bash-check` — Run automated checks (shfmt + shellcheck)
- `/bash-review` — Qualitative 5-category code review
- Async hook: Writing/editing `.sh` files triggers `cq bash check` automatically
- `/python-check` — Run automated checks (ruff format + ruff check + pyright)
- `/python-review` — Qualitative 5-category code review
- Async hook: Writing/editing `.py` files triggers `cq python check` automatically

### Plugin for Other Projects

Install cq's Claude Code integration in any project:

1. Add the cq marketplace to your project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": ["andrewesweet/cq"],
  "enabledPlugins": ["cq-bash@cq", "cq-python@cq"]
}
```

2. Or use the slash commands:

```
/plugin marketplace add andrewesweet/cq
/plugin install cq-bash@cq
/plugin install cq-python@cq
```

This gives you the check/review skills and auto-lint hooks for both languages.

**Prerequisite**: The `cq` CLI and language tools must be installed in the target project (e.g., `uv tool install git+https://github.com/andrewesweet/cq.git`). Bash requires `shfmt` and `shellcheck`. Python requires `ruff` and `pyright`.

## Testing

```bash
pytest -v
```

Tests use real `shfmt`, `shellcheck`, `ruff`, and `pyright` against fixture files (no mocking).

## Style Reference

- [Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)

## License

MIT
