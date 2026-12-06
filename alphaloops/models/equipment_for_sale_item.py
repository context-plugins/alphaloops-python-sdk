from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, SdkBaseModel
from .enums.equipment_type import EquipmentTypeOrStr


class EquipmentForSaleItem(SdkBaseModel):
    """A fleet VIN matched to a marketplace listing. equipment_type determines which extra fields are populated."""

    equipment_type: Optional[EquipmentTypeOrStr] = UNSET
    vin: Optional[str] = UNSET
    last_seen_in_inspection: OptionalNullable[Date] = UNSET
    inspection_count: Optional[int] = UNSET
    listing_title: OptionalNullable[str] = UNSET
    manufacturer: OptionalNullable[str] = UNSET
    model: OptionalNullable[str] = UNSET
    model_year: OptionalNullable[int] = UNSET
    price: OptionalNullable[float] = UNSET
    category: OptionalNullable[str] = UNSET
    description: OptionalNullable[str] = UNSET


class EquipmentForSaleItemDict(TypedDict):
    equipment_type: NotRequired[EquipmentTypeOrStr]
    vin: NotRequired[str]
    last_seen_in_inspection: NotRequired[Date | None]
    inspection_count: NotRequired[int]
    listing_title: NotRequired[str | None]
    manufacturer: NotRequired[str | None]
    model: NotRequired[str | None]
    model_year: NotRequired[int | None]
    price: NotRequired[float | None]
    category: NotRequired[str | None]
    description: NotRequired[str | None]
