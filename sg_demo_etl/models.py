from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, model_validator

from sg_demo_etl.guards import assert_payload_has_no_nric_like_strings


class DischargeMedication(BaseModel):
    drug_name: str = Field(min_length=1)
    route: str = Field(min_length=1)
    frequency: str = Field(min_length=1)
    duration_days: int | None = None
    counselling_notes: str | None = None


class DischargeMedicationBundle(BaseModel):
    """Hospital-side discharge medication list (synthetic demo)."""

    document_type: Literal["discharge_medication_bundle"]
    jurisdiction: Literal["SG"]
    patient_sync_id: str = Field(pattern=r"^DEMO-[A-Z0-9-]+$")
    generated_at_utc: str = Field(min_length=1)
    discharge_medications: list[DischargeMedication] = Field(min_length=1)

    @model_validator(mode="after")
    def _guard_demo_strings(self) -> DischargeMedicationBundle:
        assert_payload_has_no_nric_like_strings(self.model_dump(mode="json"))
        return self


class PharmacyQueueLine(BaseModel):
    """Pharmacy-side dispensing / fulfillment queue row (demo)."""

    patient_sync_id: str
    line_number: int
    drug_name: str
    route: str
    sig_text: str
    duration_days: int | None = None
    counselling_notes: str | None = None
    source_generated_at_utc: str


class PharmacyStockLineIn(BaseModel):
    """Pharmacy-side stock snapshot line (ingest)."""

    item_code: str = Field(pattern=r"^DEMO-SKU-[A-Z0-9-]+$")
    label: str = Field(min_length=1)
    qty_on_hand: int = Field(ge=0)


class PharmacyInventorySnapshot(BaseModel):
    """Pharmacy-side inventory snapshot export (synthetic demo)."""

    document_type: Literal["pharmacy_inventory_snapshot"]
    jurisdiction: Literal["SG"]
    site_sync_id: str = Field(pattern=r"^DEMO-[A-Z0-9-]+$")
    generated_at_utc: str = Field(min_length=1)
    lines: list[PharmacyStockLineIn] = Field(min_length=1)

    @model_validator(mode="after")
    def _guard_demo_strings(self) -> PharmacyInventorySnapshot:
        assert_payload_has_no_nric_like_strings(self.model_dump(mode="json"))
        return self


class PharmacyStockLineNormalized(BaseModel):
    """Pharmacy stock row after normalization (demo load target)."""

    site_sync_id: str
    source_generated_at_utc: str
    item_code: str
    label: str
    qty_on_hand: int
    low_stock: bool
