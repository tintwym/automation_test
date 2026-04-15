#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=../lib/common.sh
source "$(dirname "${BASH_SOURCE[0]}")/../lib/common.sh"

require_cmd jq

fixture="${1:-}"
[[ -n "${fixture}" ]] || die "Usage: ${0##*/} <path-to-json>"
[[ -f "${fixture}" ]] || die "Fixture not found: ${fixture}"

log "Scanning demonstration data for disallowed realistic identifiers: ${fixture}"

# NRIC/FIN-shaped tokens must not appear in demo fixtures (portfolio-safe, PDPA-conscious).
while IFS= read -r -d '' token; do
	[[ -z "${token}" ]] && continue
	if [[ "${token}" =~ ^[STFGM][0-9]{7}[A-Z]$ ]]; then
		die "Disallowed NRIC/FIN-shaped token in fixture (use DEMO-* synthetic IDs only)"
	fi
done < <(jq -r '.. | select(type == "string") | select(length > 0) | . + "\u0000"' "${fixture}")

log "No NRIC/FIN-shaped tokens detected"
