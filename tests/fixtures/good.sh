#!/bin/bash
# A well-formatted, lint-clean Bash script.

set -euo pipefail

readonly GREETING="hello"

main() {
  local name="${1:-world}"
  echo "${GREETING}, ${name}!"
}

main "$@"
