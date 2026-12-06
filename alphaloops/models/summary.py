from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Summary(SdkBaseModel):
    occurrence_count: Optional[int] = UNSET
    avg_confidence: OptionalNullable[float] = UNSET
    max_confidence: OptionalNullable[float] = UNSET


class SummaryDict(TypedDict):
    occurrence_count: NotRequired[int]
    avg_confidence: NotRequired[float | None]
    max_confidence: NotRequired[float | None]
