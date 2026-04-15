from __future__ import annotations

import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from sg_demo_etl.pipeline import (
    extract_bundle,
    run_pipeline,
    run_stock_normalize_etl,
    transform_bundle,
)


def test_fixture_round_trip(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[1]
    fixture = root / "fixtures" / "sg_demo" / "discharge_meds_bundle.json"
    out = tmp_path / "pharmacy_dispense_queue.json"
    n = run_pipeline(fixture, out)
    assert n == 2
    loaded = json.loads(out.read_text(encoding="utf-8"))
    assert loaded[0]["patient_sync_id"] == "DEMO-SYNC-00018492"
    assert "sig_text" in loaded[0]


def test_rejects_nric_shaped_token() -> None:
    bad = {
        "document_type": "discharge_medication_bundle",
        "jurisdiction": "SG",
        "patient_sync_id": "DEMO-SYNC-00018492",
        "generated_at_utc": "2026-04-15T04:00:00Z",
        "discharge_medications": [
            {
                "drug_name": "S1234567D",
                "route": "oral",
                "frequency": "OD",
            },
        ],
    }
    with pytest.raises(ValidationError):
        transform_bundle(bad)


def test_extract_bundle_missing_file(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        extract_bundle(tmp_path / "nope.json")


def test_stock_normalize_etl(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[1]
    fixture = root / "fixtures" / "sg_demo" / "pharmacy_stock_levels.json"
    out = tmp_path / "pharmacy_stock_normalized.json"
    n = run_stock_normalize_etl(fixture, out)
    assert n == 2
    loaded = json.loads(out.read_text(encoding="utf-8"))
    assert loaded[0]["site_sync_id"] == "DEMO-SITE-PHARM-01"
    assert loaded[1]["low_stock"] is True
    assert loaded[0]["low_stock"] is False
