---
name: python-check
description: Run cq python check on files or the whole repo
disable-model-invocation: true
allowed-tools:
  - Bash(cq python*)
---

# /python-check

Run automated Python quality checks (ruff format + ruff check + pyright).

## Instructions

Run the following command:

```bash
cq python check $ARGUMENTS
```

Report the output to the user. If checks fail, show the issues found.
