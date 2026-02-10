# CLAUDE.md — cq project guidance

## What is cq?

Opinionated code quality toolkit. Currently supports Bash; extensible to other languages.

## Bash Style

Follow the **Google Shell Style Guide**. Key rules:
- 2-space indentation, no tabs
- `snake_case` for variables and functions
- Always quote variables: `"${var}"`, not `$var`
- Use `[[ ]]` instead of `[ ]`
- Use `set -euo pipefail` in scripts
- Prefer `$(command)` over backticks

## Tools

- **shfmt**: Formatter. Reads `.editorconfig` for config.
- **ShellCheck**: Linter/static analyzer. Reads `.shellcheckrc` for config.
- **cq CLI**: Unified entry point for all checks.

## Commands

```bash
# Set up the project (install deps + editable install)
uv sync

# Check formatting + lint
cq bash check

# Check specific files
cq bash check --files script.sh

# Auto-fix formatting then check lint
cq bash check --fix

# Format only
cq bash format

# Run tests
pytest -v

# Invoke tasks (thin wrappers around cq CLI)
invoke bash.check
invoke bash.format
```

## Project Structure

- `src/cq/` — Installable Python package (src layout)
- `src/cq/bash/` — Bash language module (common, formatter, checker)
- `src/cq/cli.py` — CLI entry point
- `tasks/` — Invoke task definitions
- `tests/` — pytest tests with real shfmt/shellcheck (no mocking)

## Plugin Structure

The `plugins/cq-bash/` directory is the **canonical source** for Claude Code artifacts (skills, hooks). The `.claude/` directory uses symlinks into the plugin:

- `.claude/skills/bash-check` → `plugins/cq-bash/skills/bash-check`
- `.claude/skills/bash-review` → `plugins/cq-bash/skills/bash-review`
- `.claude/hooks/post_write.py` → `plugins/cq-bash/scripts/post_write.py`

`.claude/settings.json` is unchanged — it keeps the hooks section for local development. The symlinks resolve transparently.

External users can install the plugin via the marketplace:
```
/plugin marketplace add andrewesweet/cq
/plugin install cq-bash@cq
```

## Adding a New Language

1. Create `src/cq/<lang>/` subpackage with `common.py`, `formatter.py`, `checker.py`
2. Add CLI subcommand in `cli.py`
3. Add Invoke task module in `tasks/<lang>.py`
4. Add tests in `tests/`
