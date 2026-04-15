#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=lib/common.sh
source "$(dirname "${BASH_SOURCE[0]}")/lib/common.sh"

install_shellcheck() {
	if command -v shellcheck >/dev/null 2>&1; then
		log "shellcheck already installed"
		return 0
	fi
	if [[ "$(uname -s)" == "Darwin" ]] && command -v brew >/dev/null 2>&1; then
		log "Installing shellcheck via Homebrew"
		brew install shellcheck
		return 0
	fi
	if command -v apt-get >/dev/null 2>&1; then
		log "Installing shellcheck via apt"
		sudo apt-get update -y
		sudo apt-get install -y shellcheck
		return 0
	fi
	die "Could not install shellcheck automatically; install it from https://github.com/koalaman/shellcheck"
}

install_shellcheck
find "${ROOT_DIR}/scripts" -type f -name '*.sh' -exec chmod +x {} +
if command -v python3 >/dev/null 2>&1; then
	venv="${ROOT_DIR}/.venv"
	if [[ ! -x "${venv}/bin/python" ]]; then
		log "Creating Python venv at ${venv}"
		python3 -m venv "${venv}"
	fi
	log "Installing Python dependencies into venv"
	"${venv}/bin/pip" install -q -r "${ROOT_DIR}/requirements.txt" || die "pip install failed"
else
	log "python3 not found; install Python 3.10+ to run ETL locally"
fi
log "Bootstrap complete"
