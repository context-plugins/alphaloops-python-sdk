from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class MostRecent(SdkBaseModel):
    date: Optional[Date] = UNSET
    time: Optional[str] = UNSET
    location: Optional[str] = UNSET
    state: Optional[str] = UNSET
    dot_number: Optional[str] = UNSET
    inspection_id: Optional[int] = UNSET


class MostRecentDict(TypedDict):
    date: NotRequired[Date]
    time: NotRequired[str]
    location: NotRequired[str]
    state: NotRequired[str]
    dot_number: NotRequired[str]
    inspection_id: NotRequired[int]
