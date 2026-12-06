from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AccidentsSummary(SdkBaseModel):
    total: OptionalNullable[int] = UNSET
    fatalities: OptionalNullable[int] = UNSET
    injuries: OptionalNullable[int] = UNSET
    tow_away: OptionalNullable[int] = UNSET
    hazmat: OptionalNullable[int] = UNSET
    last_year: OptionalNullable[int] = UNSET
    last_180_days: OptionalNullable[int] = UNSET
    last_90_days: OptionalNullable[int] = UNSET


class AccidentsSummaryDict(TypedDict):
    total: NotRequired[int | None]
    fatalities: NotRequired[int | None]
    injuries: NotRequired[int | None]
    tow_away: NotRequired[int | None]
    hazmat: NotRequired[int | None]
    last_year: NotRequired[int | None]
    last_180_days: NotRequired[int | None]
    last_90_days: NotRequired[int | None]
