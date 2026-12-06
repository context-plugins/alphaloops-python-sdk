from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .mc_sale_listing_assets import McSaleListingAssets, McSaleListingAssetsDict
from .mc_sale_listing_authority import McSaleListingAuthority, McSaleListingAuthorityDict
from .mc_sale_listing_post import McSaleListingPost, McSaleListingPostDict
from .mc_sale_listing_safety import McSaleListingSafety, McSaleListingSafetyDict


class McSaleListing(SdkBaseModel):
    seller_name: OptionalNullable[str] = UNSET
    phone: OptionalNullable[str] = UNSET
    email: OptionalNullable[str] = UNSET
    asking_price: OptionalNullable[str] = UNSET
    authority_age: OptionalNullable[str] = UNSET
    post_url: OptionalNullable[str] = UNSET
    source_file: OptionalNullable[str] = UNSET
    confidence: OptionalNullable[float] = UNSET
    """0–1 match confidence for this observation"""

    reasoning: OptionalNullable[str] = UNSET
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
    """Parsed numeric price; the legacy asking_price string is retained for backwards compatibility"""

    sold: OptionalNullable[bool] = UNSET
    """true once a sold marker is detected on the post; expect lag"""


class McSaleListingDict(TypedDict):
    seller_name: NotRequired[str | None]
    phone: NotRequired[str | None]
    email: NotRequired[str | None]
    asking_price: NotRequired[str | None]
    authority_age: NotRequired[str | None]
    post_url: NotRequired[str | None]
    source_file: NotRequired[str | None]
    confidence: NotRequired[float | None]
    reasoning: NotRequired[str | None]
    post: NotRequired[McSaleListingPostDict | None]
    authority: NotRequired[McSaleListingAuthorityDict | None]
    safety: NotRequired[McSaleListingSafetyDict | None]
    included_assets: NotRequired[McSaleListingAssetsDict | None]
    asking_price_usd: NotRequired[float | None]
    sold: NotRequired[bool | None]
