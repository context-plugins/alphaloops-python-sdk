from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Truck(SdkBaseModel):
    vin: Optional[str] = UNSET
    dot_number: Optional[str] = UNSET
    cab_type: Optional[str] = UNSET
    make: Optional[str] = UNSET
    model: Optional[str] = UNSET
    model_year: Optional[int] = UNSET
    engine_manufacturer: Optional[str] = UNSET
    engine_model: Optional[str] = UNSET
    engine_displacement: Optional[str] = UNSET
    engine_type: Optional[str] = UNSET
    engine_cylinders: Optional[int] = UNSET
    license_plate: Optional[str] = UNSET
    manufactured_by: Optional[str] = UNSET
    manufactured_in: Optional[str] = UNSET
    gross_weight: Optional[int] = UNSET
    body_type: Optional[str] = UNSET
    brake_system_type: Optional[str] = UNSET
    plant_city: Optional[str] = UNSET
    plant_state: Optional[str] = UNSET


class TruckDict(TypedDict):
    vin: NotRequired[str]
    dot_number: NotRequired[str]
    cab_type: NotRequired[str]
    make: NotRequired[str]
    model: NotRequired[str]
    model_year: NotRequired[int]
    engine_manufacturer: NotRequired[str]
    engine_model: NotRequired[str]
    engine_displacement: NotRequired[str]
    engine_type: NotRequired[str]
    engine_cylinders: NotRequired[int]
    license_plate: NotRequired[str]
    manufactured_by: NotRequired[str]
    manufactured_in: NotRequired[str]
    gross_weight: NotRequired[int]
    body_type: NotRequired[str]
    brake_system_type: NotRequired[str]
    plant_city: NotRequired[str]
    plant_state: NotRequired[str]
