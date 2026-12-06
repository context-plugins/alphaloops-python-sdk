from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Engagement(SdkBaseModel):
    likes: Optional[int] = UNSET
    comments: Optional[int] = UNSET
    shares: Optional[int] = UNSET


class EngagementDict(TypedDict):
    likes: NotRequired[int]
    comments: NotRequired[int]
    shares: NotRequired[int]
