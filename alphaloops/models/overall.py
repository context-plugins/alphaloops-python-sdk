from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Overall(SdkBaseModel):
    """FIXED — computed against the canonical peer model; never moves with peer_group"""

    score: OptionalNullable[float] = UNSET
    grade: OptionalNullable[str] = UNSET
    peer_percentile: OptionalNullable[float] = UNSET
    """Standing within the chosen lens (mean of scored metric percentiles)"""

    industry_percentile: OptionalNullable[float] = UNSET
    data_confidence: OptionalNullable[str] = UNSET


class OverallDict(TypedDict):
    score: NotRequired[float | None]
    grade: NotRequired[str | None]
    peer_percentile: NotRequired[float | None]
    industry_percentile: NotRequired[float | None]
    data_confidence: NotRequired[str | None]
