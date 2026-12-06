from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, OptionalNullable, SdkBaseModel


class CarrierSafetyBenchmarkViolation(SdkBaseModel):
    times_cited: OptionalNullable[int] = UNSET
    last_cited_date: OptionalNullable[Date] = UNSET
    days_since: OptionalNullable[int] = UNSET
    trend_direction: OptionalNullable[str] = UNSET
    trend_slope_per_yr: OptionalNullable[float] = UNSET
    rate_per_1k: OptionalNullable[float] = UNSET
    """The rate the carrier is judged on, per the eligible_denominator rule"""

    total_inspections: OptionalNullable[int] = UNSET
    q_citations: OptionalNullable[list[float]] = UNSET
    """Trailing quarters, oldest first"""

    q_inspections: OptionalNullable[list[float]] = UNSET
    q_inspections_eligible: OptionalNullable[list[float]] = UNSET


class CarrierSafetyBenchmarkViolationDict(TypedDict):
    times_cited: NotRequired[int | None]
    last_cited_date: NotRequired[Date | None]
    days_since: NotRequired[int | None]
    trend_direction: NotRequired[str | None]
    trend_slope_per_yr: NotRequired[float | None]
    rate_per_1k: NotRequired[float | None]
    total_inspections: NotRequired[int | None]
    q_citations: NotRequired[list[float] | None]
    q_inspections: NotRequired[list[float] | None]
    q_inspections_eligible: NotRequired[list[float] | None]
