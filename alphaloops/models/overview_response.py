from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OverviewResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    overview: Optional[str] = UNSET
    highlights: Optional[list[str]] = UNSET


class OverviewResponseDict(TypedDict):
    dot_number: NotRequired[str]
    overview: NotRequired[str]
    highlights: NotRequired[list[str]]
