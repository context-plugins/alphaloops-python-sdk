from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .engagement import Engagement, EngagementDict
from .enums.source import SourceOrStr


class McSaleListingPost(SdkBaseModel):
    """Source-post metadata. The whole group is null when the source post is no longer available."""

    source: Optional[SourceOrStr] = UNSET
    source_url: OptionalNullable[str] = UNSET
    source_name: OptionalNullable[str] = UNSET
    posted_at: OptionalNullable[str] = UNSET
    engagement: OptionalNullable[Engagement] = UNSET


class McSaleListingPostDict(TypedDict):
    source: NotRequired[SourceOrStr]
    source_url: NotRequired[str | None]
    source_name: NotRequired[str | None]
    posted_at: NotRequired[str | None]
    engagement: NotRequired[EngagementDict | None]
