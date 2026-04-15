SHELL := /bin/bash
.SHELLFLAGS := -euo pipefail -c

.PHONY: help lint ci docker-build healthcare

help:
	@echo "Targets: lint, healthcare (SG demo fixtures only), ci (lint + healthcare), docker-build"

lint:
	@./scripts/lint.sh

ci:
	@./scripts/ci.sh

healthcare:
	@./scripts/healthcare/run_all_checks.sh

docker-build:
	docker build -t automation-local .
