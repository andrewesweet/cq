# cq

Opinionated code quality toolkit. Currently supports **Bash** with `shfmt` (formatting) and `ShellCheck` (linting/static analysis).

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/) — `curl -LsSf https://astral.sh/uv/install.sh | sh`
- [shfmt](https://github.com/mvdan/sh) — `go install mvdan.cc/sh/v3/cmd/shfmt@latest`
- [ShellCheck](https://www.shellcheck.net/) — `apt install shellcheck` or [download](https://github.com/koalaman/shellcheck/releases)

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

### Invoke Tasks

```bash
invoke bash.check
invoke bash.check --fix
invoke bash.format
```

## Pre-commit

cq ships a local pre-commit hook. After installing cq:

```bash
uvx pre-commit install
```

Staged `.sh` files will be checked on every commit.

## VS Code

Install the recommended extensions when prompted (or run "Extensions: Show Recommended Extensions"):

- **Bash IDE** (`mads-hartmann.bash-ide-vscode`)
- **shfmt** (`mkhl.shfmt`)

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

- `/bash-check` — Run automated checks
- `/bash-review` — Qualitative 5-category code review
- Async hook: Writing/editing `.sh` files triggers `cq bash check` automatically

### Plugin for Other Projects

Install cq's Claude Code integration in any project:

1. Add the cq marketplace to your project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": ["andrewesweet/cq"],
  "enabledPlugins": ["cq-bash@cq"]
}
```

2. Or use the slash commands:

```
/plugin marketplace add andrewesweet/cq
/plugin install cq-bash@cq
```

This gives you `/bash-check`, `/bash-review`, and the auto-lint hook.

**Prerequisite**: The `cq` CLI, `shfmt`, and `shellcheck` must be installed in the target project (e.g., `uv tool install git+https://github.com/andrewesweet/cq.git`).

## Testing

```bash
pytest -v
```

Tests use real `shfmt` and `shellcheck` against fixture files (no mocking).

## Style Reference

[Google Shell Style Guide](https://google.github.io/styleguide/shellguide.html)

## License

MIT
