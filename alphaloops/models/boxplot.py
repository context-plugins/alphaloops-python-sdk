from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Boxplot(SdkBaseModel):
    min: Optional[float] = UNSET
    p10: Optional[float] = UNSET
    p25: Optional[float] = UNSET
    p50: Optional[float] = UNSET
    p75: Optional[float] = UNSET
    p90: Optional[float] = UNSET
    max: Optional[float] = UNSET


class BoxplotDict(TypedDict):
    min: NotRequired[float]
    p10: NotRequired[float]
    p25: NotRequired[float]
    p50: NotRequired[float]
    p75: NotRequired[float]
    p90: NotRequired[float]
    max: NotRequired[float]
