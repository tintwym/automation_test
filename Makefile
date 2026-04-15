SHELL := /bin/bash
.SHELLFLAGS := -euo pipefail -c

.PHONY: help lint ci docker-build

help:
	@echo "Targets: lint (shellcheck), ci (lint + checks), docker-build"

lint:
	@./scripts/lint.sh

ci:
	@./scripts/ci.sh

docker-build:
	docker build -t automation-local .
