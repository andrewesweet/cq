---
name: bash-check
description: Run cq bash check on files or the whole repo
disable-model-invocation: true
allowed-tools:
  - Bash(cq bash*)
---

# /bash-check

Run automated Bash quality checks (shfmt + shellcheck).

## Instructions

Run the following command:

```bash
cq bash check $ARGUMENTS
```

Report the output to the user. If checks fail, show the issues found.
