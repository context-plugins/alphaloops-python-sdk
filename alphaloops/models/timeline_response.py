from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .timeline_event import TimelineEvent, TimelineEventDict


class TimelineResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total: Optional[int] = UNSET
    category_counts: Optional[dict[str, int]] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    events: Optional[list[TimelineEvent]] = UNSET


class TimelineResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total: NotRequired[int]
    category_counts: NotRequired[dict[str, int]]
    limit: NotRequired[int]
    offset: NotRequired[int]
    events: NotRequired[list[TimelineEventDict]]
