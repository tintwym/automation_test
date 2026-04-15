#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=../lib/common.sh
source "$(dirname "${BASH_SOURCE[0]}")/../lib/common.sh"

log "Running Singapore hospital–pharmacy demonstration checks (synthetic data only)"

fixture="${ROOT_DIR}/fixtures/sg_demo/discharge_meds_bundle.json"
[[ -f "${fixture}" ]] || die "Missing fixture: ${fixture}"

"${ROOT_DIR}/scripts/healthcare/validate_discharge_bundle.sh" "${fixture}"
"${ROOT_DIR}/scripts/healthcare/guard_demonstration_data.sh" "${fixture}"

shopt -s nullglob
extras=( "${ROOT_DIR}/fixtures/sg_demo/"*.json )
for f in "${extras[@]}"; do
	[[ "${f}" == "${fixture}" ]] && continue
	"${ROOT_DIR}/scripts/healthcare/guard_demonstration_data.sh" "${f}"
done
shopt -u nullglob

log "Healthcare demonstration checks finished successfully"
