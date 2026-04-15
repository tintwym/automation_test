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

install_jq() {
	if command -v jq >/dev/null 2>&1; then
		log "jq already installed"
		return 0
	fi
	if [[ "$(uname -s)" == "Darwin" ]] && command -v brew >/dev/null 2>&1; then
		log "Installing jq via Homebrew"
		brew install jq
		return 0
	fi
	if command -v apt-get >/dev/null 2>&1; then
		log "Installing jq via apt"
		sudo apt-get update -y
		sudo apt-get install -y jq
		return 0
	fi
	die "Could not install jq automatically; see https://jqlang.github.io/jq/download/"
}

install_shellcheck
install_jq
find "${ROOT_DIR}/scripts" -type f -name '*.sh' -exec chmod +x {} +
log "Bootstrap complete"
