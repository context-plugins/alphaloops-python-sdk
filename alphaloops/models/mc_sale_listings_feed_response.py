from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .mc_sale_feed_item import McSaleFeedItem, McSaleFeedItemDict


class McSaleListingsFeedResponse(SdkBaseModel):
    listings: Optional[list[McSaleFeedItem]] = UNSET
    limit: Optional[int] = UNSET
    has_more: Optional[bool] = UNSET
    next_cursor: OptionalNullable[str] = UNSET
    """Opaque keyset cursor — pass back verbatim; page/offset params return 400"""


class McSaleListingsFeedResponseDict(TypedDict):
    listings: NotRequired[list[McSaleFeedItemDict]]
    limit: NotRequired[int]
    has_more: NotRequired[bool]
    next_cursor: NotRequired[str | None]
