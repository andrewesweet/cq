# Bash Review Checklist

## 1. Google Shell Style

- 2-space indentation, no tabs
- `snake_case` for functions and variables
- Proper quoting: `"${var}"` not `$var`
- `[[ ]]` instead of `[ ]` for tests
- Functions declared as `func_name() {` (no `function` keyword)
- Meaningful variable names

## 2. Security

- No unquoted variables in commands
- No `eval` or uncontrolled command substitution
- Proper input validation
- No hardcoded secrets or credentials
- Safe temporary file handling (`mktemp`)
- No world-writable files created

## 3. Anti-patterns

- `set -euo pipefail` at script start
- No useless `cat` (`cat file | grep` → `grep file`)
- No `which` (use `command -v`)
- Error handling on `cd` and other fallible commands
- No unintended glob expansion
- Proper exit codes

## 4. Readability

- Clear comments explaining non-obvious logic
- Consistent naming conventions
- Logical function decomposition
- Reasonable function length (< 50 lines)
- `main` function pattern for scripts

## 5. Portability

- Explicit `#!/bin/bash` shebang
- No bashisms if targeting `sh`, or explicit bash requirement
- No GNU-specific flags without checking availability
- Works on both Linux and macOS (or documents platform requirements)
