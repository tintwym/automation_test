"""Hospital-shaped demo data: ingest exports (e.g. discharge medication bundles)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from sg_demo_etl.models import DischargeMedicationBundle


def read_json(path: Path) -> dict[str, Any]:
    """Extract: read a JSON document from disk."""
    raw = path.read_text(encoding="utf-8")
    return json.loads(raw)


def parse_discharge_bundle(data: dict[str, Any]) -> DischargeMedicationBundle:
    """Transform (validate): hospital discharge bundle → typed model."""
    return DischargeMedicationBundle.model_validate(data)
