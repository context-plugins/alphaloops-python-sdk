from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class CarrierSafetyBenchmarkResponse(SdkBaseModel):
    name: OptionalNullable[str] = UNSET
    profile: Optional[dict[str, Any]] = UNSET
    """The carrier’s axis values (region, carrier_type, fleet_size, radius, equipment, cab, mileage)"""


class CarrierSafetyBenchmarkResponseDict(TypedDict):
    name: NotRequired[str | None]
    profile: NotRequired[dict[str, Any]]
