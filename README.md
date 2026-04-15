# automation_test

Portfolio automation focused on **hospital data** and **pharmacy data** in a **Singapore-context demonstration**: Python **ETL** (extract → validate/transform → load), plus shell linting in CI. **Synthetic fixtures only** — no vendor or institution names.

## Data domains (what “hospital + pharmacy” means here)

| Domain | Example in this repo | Typical real-world sources (not implemented) |
|--------|----------------------|---------------------------------------------|
| **Hospital** | `fixtures/sg_demo/discharge_meds_bundle.json` | Discharge / e‑prescribing exports, coded orders, encounter-linked medication lists |
| **Pharmacy** | `fixtures/sg_demo/pharmacy_stock_levels.json` | Inventory snapshots, dispensing logs, fulfillment queues |

Both paths use **Pydantic** validation, **DEMO-*** synthetic identifiers, and a guard against **NRIC/FIN-shaped** strings in payloads (`sg_demo_etl/guards.py`).

This is **not** a clinical product, **not** legal or regulatory advice, and **not** connected to any real hospital or pharmacy.

## ETL jobs

| Command | Flow |
|---------|------|
| `run_etl.py discharge-to-queue` | Hospital discharge bundle → `PharmacyQueueLine` rows → dispense queue JSON |
| `run_etl.py stock-normalize` | Pharmacy inventory snapshot → normalized stock rows (e.g. `low_stock` flag) |

Code layout: `sg_demo_etl/hospital.py` (ingest/validate hospital-shaped JSON), `sg_demo_etl/pharmacy.py` (pharmacy queue + stock transforms and loads), `sg_demo_etl/pipeline.py` (orchestration).

## Quick start

```bash
./scripts/bootstrap.sh   # shellcheck + .venv + deps + chmod scripts
make ci                    # shellcheck + pytest + both ETL jobs (uses .venv)
```

`make ci` creates `.venv/` if needed (macOS Homebrew Python is **PEP 668**-managed).

Manual ETL (same as `make etl`):

```bash
make etl
# or, after ./scripts/bootstrap.sh:
.venv/bin/python run_etl.py discharge-to-queue \
  --input fixtures/sg_demo/discharge_meds_bundle.json \
  --output build/sg_demo/pharmacy_dispense_queue.json
.venv/bin/python run_etl.py stock-normalize \
  --input fixtures/sg_demo/pharmacy_stock_levels.json \
  --output build/sg_demo/pharmacy_stock_normalized.json
```

## Synthetic data rules

- Hospital: `patient_sync_id` must match `^DEMO-...`.
- Pharmacy stock: `site_sync_id` and `item_code` must match `^DEMO-...` / `^DEMO-SKU-...` patterns in `sg_demo_etl/models.py`.
- No string in validated payloads may match a full-string NRIC/FIN-like pattern.

## Docker

```bash
make docker-build
```

The image runs the same `make ci` entrypoint as GitHub Actions.
