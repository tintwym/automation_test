"""Pharmacy-shaped demo data: dispensing queue rows and inventory normalization."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from sg_demo_etl.models import (
    DischargeMedicationBundle,
    PharmacyInventorySnapshot,
    PharmacyQueueLine,
    PharmacyStockLineNormalized,
)


def discharge_bundle_to_queue_lines(bundle: DischargeMedicationBundle) -> list[PharmacyQueueLine]:
    """Transform: hospital discharge bundle → pharmacy work-queue rows (demo)."""
    lines: list[PharmacyQueueLine] = []
    for idx, med in enumerate(bundle.discharge_medications, start=1):
        sig_text = f"{med.frequency} · {med.route}"
        lines.append(
            PharmacyQueueLine(
                patient_sync_id=bundle.patient_sync_id,
                line_number=idx,
                drug_name=med.drug_name,
                route=med.route,
                sig_text=sig_text,
                duration_days=med.duration_days,
                counselling_notes=med.counselling_notes,
                source_generated_at_utc=bundle.generated_at_utc,
            )
        )
    return lines


def write_dispense_queue_json(path: Path, lines: list[PharmacyQueueLine]) -> None:
    """Load: write normalized dispense queue JSON for downstream systems (demo)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = [line.model_dump(mode="json") for line in lines]
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def parse_inventory_snapshot(data: dict[str, Any]) -> PharmacyInventorySnapshot:
    """Transform (validate): pharmacy inventory export → typed model."""
    return PharmacyInventorySnapshot.model_validate(data)


def inventory_snapshot_to_normalized_rows(
    snapshot: PharmacyInventorySnapshot,
    *,
    low_stock_threshold: int = 25,
) -> list[PharmacyStockLineNormalized]:
    """Transform: inventory snapshot → analytics-friendly rows (demo)."""
    rows: list[PharmacyStockLineNormalized] = []
    for line in snapshot.lines:
        rows.append(
            PharmacyStockLineNormalized(
                site_sync_id=snapshot.site_sync_id,
                source_generated_at_utc=snapshot.generated_at_utc,
                item_code=line.item_code,
                label=line.label,
                qty_on_hand=line.qty_on_hand,
                low_stock=line.qty_on_hand < low_stock_threshold,
            )
        )
    return rows


def write_stock_normalized_json(path: Path, rows: list[PharmacyStockLineNormalized]) -> None:
    """Load: write normalized pharmacy stock file (demo)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = [row.model_dump(mode="json") for row in rows]
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
