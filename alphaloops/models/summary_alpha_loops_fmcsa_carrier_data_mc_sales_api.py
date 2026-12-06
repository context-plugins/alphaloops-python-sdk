from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class SummaryAlphaLoopsFmcsaCarrierDataMcSalesApi(SdkBaseModel):
    occurrence_count: Optional[int] = UNSET
    avg_confidence: OptionalNullable[float] = UNSET
    """0-1; treat < 0.4 as weak"""

    max_confidence: OptionalNullable[float] = UNSET


class SummaryAlphaLoopsFmcsaCarrierDataMcSalesApiDict(TypedDict):
    occurrence_count: NotRequired[int]
    avg_confidence: NotRequired[float | None]
    max_confidence: NotRequired[float | None]
