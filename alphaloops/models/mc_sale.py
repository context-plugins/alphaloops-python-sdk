from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .carrier import Carrier, CarrierDict
from .mc_sale_listing import McSaleListing, McSaleListingDict
from .summary import Summary, SummaryDict


class McSale(SdkBaseModel):
    mc_numbers: Optional[list[str]] = UNSET
    carrier: Optional[Carrier] = UNSET
    summary: Optional[Summary] = UNSET
    listings: Optional[list[McSaleListing]] = UNSET
    first_seen: OptionalNullable[RFC3339DateTime] = UNSET
    last_seen: OptionalNullable[RFC3339DateTime] = UNSET


class McSaleDict(TypedDict):
    mc_numbers: NotRequired[list[str]]
    carrier: NotRequired[CarrierDict]
    summary: NotRequired[SummaryDict]
    listings: NotRequired[list[McSaleListingDict]]
    first_seen: NotRequired[RFC3339DateTime | None]
    last_seen: NotRequired[RFC3339DateTime | None]
