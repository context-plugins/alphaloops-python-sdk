from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class InspectionsSummary(SdkBaseModel):
    """Out-of-service and violation counts live here (nested), not at the top level."""

    total: OptionalNullable[int] = UNSET
    driver_oos_total: OptionalNullable[int] = UNSET
    vehicle_oos_total: OptionalNullable[int] = UNSET
    driver_violations_total: OptionalNullable[int] = UNSET
    vehicle_violations_total: OptionalNullable[int] = UNSET
    hazmat_violations_total: OptionalNullable[int] = UNSET
    last_year: OptionalNullable[int] = UNSET
    last_90_days: OptionalNullable[int] = UNSET


class InspectionsSummaryDict(TypedDict):
    total: NotRequired[int | None]
    driver_oos_total: NotRequired[int | None]
    vehicle_oos_total: NotRequired[int | None]
    driver_violations_total: NotRequired[int | None]
    vehicle_violations_total: NotRequired[int | None]
    hazmat_violations_total: NotRequired[int | None]
    last_year: NotRequired[int | None]
    last_90_days: NotRequired[int | None]
