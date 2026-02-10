---
name: bash-review
description: Qualitative Bash code review across 5 categories
context: fork
allowed-tools:
  - Read
  - Grep
  - Glob
  - Bash(cq bash*)
---

# /bash-review

Perform a qualitative review of Bash scripts. Review the files specified in `$ARGUMENTS` (or all `.sh` files if none specified).

## Instructions

1. First, run `cq bash check` on the target files to get automated findings.
2. Then read each file and review against the checklist in `checklist.md` (in this skill's directory).
3. Report findings organized by the 5 categories in the checklist.
4. For each category, provide:
   - Status: PASS, WARN, or FAIL
   - Specific findings with file and line references
   - Suggested fixes where applicable
