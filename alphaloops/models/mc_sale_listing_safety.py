from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class McSaleListingSafety(SdkBaseModel):
    """Safety stats as claimed in the post text, not FMCSA records."""

    total_inspections: OptionalNullable[int] = UNSET
    total_violations: OptionalNullable[int] = UNSET
    total_crashes: OptionalNullable[int] = UNSET
    vehicle_oos_pct: OptionalNullable[float] = UNSET
    driver_oos_pct: OptionalNullable[float] = UNSET
    vehicle_oos_count: OptionalNullable[int] = UNSET
    driver_oos_count: OptionalNullable[int] = UNSET


class McSaleListingSafetyDict(TypedDict):
    total_inspections: NotRequired[int | None]
    total_violations: NotRequired[int | None]
    total_crashes: NotRequired[int | None]
    vehicle_oos_pct: NotRequired[float | None]
    driver_oos_pct: NotRequired[float | None]
    vehicle_oos_count: NotRequired[int | None]
    driver_oos_count: NotRequired[int | None]
