SHELL := /bin/bash
.SHELLFLAGS := -euo pipefail -c

.PHONY: help lint ci docker-build etl test

help:
	@echo "Targets: lint, etl (Python demo pipeline), test (pytest), ci (lint + Python ETL), docker-build"

lint:
	@./scripts/lint.sh

ci:
	@./scripts/ci.sh

etl:
	@test -x .venv/bin/python || python3 -m venv .venv
	@.venv/bin/pip install -q -r requirements.txt
	@.venv/bin/python run_etl.py discharge-to-queue \
		--input fixtures/sg_demo/discharge_meds_bundle.json \
		--output build/sg_demo/pharmacy_dispense_queue.json
	@.venv/bin/python run_etl.py stock-normalize \
		--input fixtures/sg_demo/pharmacy_stock_levels.json \
		--output build/sg_demo/pharmacy_stock_normalized.json

test:
	@test -x .venv/bin/python || python3 -m venv .venv
	@.venv/bin/pip install -q -r requirements.txt
	@.venv/bin/python -m pytest -q

docker-build:
	docker build -t automation-local .
