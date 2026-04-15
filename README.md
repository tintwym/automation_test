# automation_test

Portfolio automation for a **Singapore-context hospital → pharmacy** handoff **demonstration**: shell-based checks in CI, synthetic fixtures only, no vendor or institution names.

## What this repo does

- **Lint:** `shellcheck` on all Bash under `scripts/`.
- **Demo track:** Validates a **discharge medication bundle** JSON (`fixtures/sg_demo/`) and rejects **NRIC/FIN-shaped** strings so demo data stays obviously non-real (PDPA-conscious habit for public artifacts).

This is **not** a clinical product, **not** legal or regulatory advice, and **not** connected to any real hospital or pharmacy.

## Flow (conceptual)

1. **Discharge planning** produces a structured medication list (here: a JSON bundle with counselling-oriented fields).
2. **Automation** (CI / local `make ci`) validates shape, required fields, and synthetic ID rules before anything downstream (e.g. pharmacy queueing systems in a real environment) would consume the payload.

## Quick start

```bash
./scripts/bootstrap.sh   # shellcheck + jq + chmod scripts
make ci
```

## Synthetic data rules

- Patient correlation IDs must match `^DEMO-...` (see `scripts/healthcare/validate_discharge_bundle.sh`).
- Fixtures must not contain tokens matching NRIC/FIN-style patterns (see `scripts/healthcare/guard_demonstration_data.sh`).

## Docker

```bash
make docker-build
```

The image runs the same `make ci` entrypoint as GitHub Actions.
