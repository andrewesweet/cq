---
name: python-review
description: Qualitative Python code review across 5 categories
context: fork
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash(cq python*)
---

# /python-review

Perform a qualitative review of Python code. Review the files specified in `$ARGUMENTS` (or all `.py` files if none specified).

## Instructions

1. First, run `cq python check` on the target files to get automated findings.
2. Then read each file and review against the checklist in `checklist.md` (in this skill's directory).
3. Report findings organized by the 5 categories in the checklist.
4. For each category, provide:
   - Status: PASS, WARN, or FAIL
   - Specific findings with file and line references
   - Suggested fixes where applicable
