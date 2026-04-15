#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=../lib/common.sh
source "$(dirname "${BASH_SOURCE[0]}")/../lib/common.sh"

require_cmd jq

fixture="${1:-}"
[[ -n "${fixture}" ]] || die "Usage: ${0##*/} <path-to-bundle.json>"
[[ -f "${fixture}" ]] || die "Fixture not found: ${fixture}"

log "Validating discharge medication bundle: ${fixture}"

jq -e '.document_type == "discharge_medication_bundle"' "${fixture}" >/dev/null \
	|| die "document_type must be discharge_medication_bundle"
jq -e '.jurisdiction == "SG"' "${fixture}" >/dev/null \
	|| die "jurisdiction must be SG for this demo track"
jq -e '.patient_sync_id | test("^DEMO-[A-Z0-9-]+$")' "${fixture}" >/dev/null \
	|| die "patient_sync_id must be synthetic (pattern ^DEMO-...)"
jq -e '.generated_at_utc | length > 0' "${fixture}" >/dev/null \
	|| die "generated_at_utc is required"
jq -e '(.discharge_medications | type) == "array" and (.discharge_medications | length) > 0' "${fixture}" >/dev/null \
	|| die "discharge_medications must be a non-empty array"

jq -e '.discharge_medications | map(
	(.drug_name | type == "string" and length > 0)
	and (.route | type == "string" and length > 0)
	and (.frequency | type == "string" and length > 0)
) | all' "${fixture}" >/dev/null \
	|| die "Each medication requires non-empty drug_name, route, and frequency"

log "Bundle structure OK"
