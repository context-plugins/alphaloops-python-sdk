from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .mc_sale_listing_assets import McSaleListingAssets, McSaleListingAssetsDict
from .mc_sale_listing_authority import McSaleListingAuthority, McSaleListingAuthorityDict
from .mc_sale_listing_post import McSaleListingPost, McSaleListingPostDict
from .mc_sale_listing_safety import McSaleListingSafety, McSaleListingSafetyDict


class McSaleFeedItem(SdkBaseModel):
    """One raw listing from the cross-source feed, independent of carrier resolution."""

    id: Optional[str] = UNSET
    """source-prefixed stable id, e.g. "facebook_group:<uuid>"
    """

    post_url: OptionalNullable[str] = UNSET
    post_text: OptionalNullable[str] = UNSET
    seller_name: OptionalNullable[str] = UNSET
    phone: OptionalNullable[str] = UNSET
    email: OptionalNullable[str] = UNSET
    linked_dot_numbers: Optional[list[int]] = UNSET
    """DOTs this listing has been resolved to (empty when unresolved)"""

    post: OptionalNullable[McSaleListingPost] = UNSET
    """Source-post metadata. The whole group is null when the source post is no longer available."""

    authority: OptionalNullable[McSaleListingAuthority] = UNSET
    """Authority details extracted from the post text — the SELLER’S CLAIMS, not FMCSA records; cross-check against
    /authority."""

    safety: OptionalNullable[McSaleListingSafety] = UNSET
    """Safety stats as claimed in the post text, not FMCSA records."""

    included_assets: OptionalNullable[McSaleListingAssets] = UNSET
    """What the seller says is included. Booleans are tri-state: null means the post didn’t mention it."""

    asking_price_usd: OptionalNullable[float] = UNSET
    """Parsed numeric price; null when unparsed or outside $1-$1M sanity bounds"""

    sold: OptionalNullable[bool] = UNSET
    """true once a sold marker is detected; expect lag"""


class McSaleFeedItemDict(TypedDict):
    id: NotRequired[str]
    post_url: NotRequired[str | None]
    post_text: NotRequired[str | None]
    seller_name: NotRequired[str | None]
    phone: NotRequired[str | None]
    email: NotRequired[str | None]
    linked_dot_numbers: NotRequired[list[int]]
    post: NotRequired[McSaleListingPostDict | None]
    authority: NotRequired[McSaleListingAuthorityDict | None]
    safety: NotRequired[McSaleListingSafetyDict | None]
    included_assets: NotRequired[McSaleListingAssetsDict | None]
    asking_price_usd: NotRequired[float | None]
    sold: NotRequired[bool | None]
