#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=lib/common.sh
source "$(dirname "${BASH_SOURCE[0]}")/lib/common.sh"

require_cmd shellcheck

FILES=()
while IFS= read -r file; do
	[[ -n "${file}" ]] && FILES+=("${file}")
done < <(find "${ROOT_DIR}/scripts" -type f -name '*.sh' | sort)
[[ ${#FILES[@]} -eq 0 ]] && die "No shell scripts found under scripts/"

log "Running shellcheck on ${#FILES[@]} script(s)"
shellcheck -x -P "${ROOT_DIR}/scripts/healthcare:${ROOT_DIR}/scripts" "${FILES[@]}"
log "shellcheck OK"
