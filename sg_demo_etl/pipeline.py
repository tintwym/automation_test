"""Orchestration for hospital ↔ pharmacy demo ETL jobs."""

from __future__ import annotations

from pathlib import Path

from sg_demo_etl import hospital, pharmacy
from sg_demo_etl.models import PharmacyQueueLine


def extract_bundle(path: Path) -> dict:
    """Back-compat helper for tests: read JSON object from disk."""
    return hospital.read_json(path)


def transform_bundle(data: dict) -> list[PharmacyQueueLine]:
    """Back-compat helper for tests: validate discharge bundle → queue lines."""
    bundle = hospital.parse_discharge_bundle(data)
    return pharmacy.discharge_bundle_to_queue_lines(bundle)


def run_discharge_to_queue_etl(input_path: Path, output_path: Path) -> int:
    """
    ETL: hospital discharge bundle → pharmacy dispense queue JSON.
    Returns number of queue lines written.
    """
    data = hospital.read_json(input_path)
    bundle = hospital.parse_discharge_bundle(data)
    lines = pharmacy.discharge_bundle_to_queue_lines(bundle)
    pharmacy.write_dispense_queue_json(output_path, lines)
    return len(lines)


def run_stock_normalize_etl(input_path: Path, output_path: Path) -> int:
    """
    ETL: pharmacy inventory snapshot → normalized stock rows JSON.
    Returns number of rows written.
    """
    data = hospital.read_json(input_path)
    snapshot = pharmacy.parse_inventory_snapshot(data)
    rows = pharmacy.inventory_snapshot_to_normalized_rows(snapshot)
    pharmacy.write_stock_normalized_json(output_path, rows)
    return len(rows)


def run_pipeline(input_path: Path, output_path: Path) -> int:
    """Alias for the primary hospital→pharmacy handoff pipeline."""
    return run_discharge_to_queue_etl(input_path, output_path)
