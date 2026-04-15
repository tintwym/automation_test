#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=lib/common.sh
source "$(dirname "${BASH_SOURCE[0]}")/lib/common.sh"

log "Starting CI pipeline"
"${ROOT_DIR}/scripts/lint.sh"
"${ROOT_DIR}/scripts/healthcare/run_all_checks.sh"
log "CI pipeline finished successfully"
