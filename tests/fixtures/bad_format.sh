#!/bin/bash
# Poorly formatted — shfmt should flag this.

set -euo pipefail

main(){
    local name="${1:-world}"
    echo  "${name}"
    if [[ -n "${name}" ]];then
        echo "ok"
    fi
}

main "$@"
