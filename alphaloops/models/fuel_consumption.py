from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class FuelConsumption(SdkBaseModel):
    estimated_annual_gallons: OptionalNullable[float] = UNSET
    estimated_monthly_gallons: OptionalNullable[float] = UNSET
    confidence: OptionalNullable[str] = UNSET


class FuelConsumptionDict(TypedDict):
    estimated_annual_gallons: NotRequired[float | None]
    estimated_monthly_gallons: NotRequired[float | None]
    confidence: NotRequired[str | None]
