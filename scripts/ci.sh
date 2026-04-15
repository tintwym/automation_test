#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=lib/common.sh
source "$(dirname "${BASH_SOURCE[0]}")/lib/common.sh"

log "Starting CI pipeline"
"${ROOT_DIR}/scripts/lint.sh"
command -v python3 >/dev/null 2>&1 || die "python3 is required for ETL checks"
(
	cd "${ROOT_DIR}" || die "Could not cd to ${ROOT_DIR}"
	venv="${ROOT_DIR}/.venv"
	if [[ ! -x "${venv}/bin/python" ]]; then
		log "Creating Python venv at ${venv}"
		python3 -m venv "${venv}"
	fi
	"${venv}/bin/pip" install -q -r requirements.txt
	"${venv}/bin/python" -m pytest -q
	"${venv}/bin/python" run_etl.py discharge-to-queue \
		--input fixtures/sg_demo/discharge_meds_bundle.json \
		--output build/sg_demo/pharmacy_dispense_queue.json
	"${venv}/bin/python" run_etl.py stock-normalize \
		--input fixtures/sg_demo/pharmacy_stock_levels.json \
		--output build/sg_demo/pharmacy_stock_normalized.json
)
log "CI pipeline finished successfully"
