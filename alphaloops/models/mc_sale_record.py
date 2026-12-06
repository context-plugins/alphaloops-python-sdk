from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .carrier import Carrier, CarrierDict
from .mc_sale_listing import McSaleListing, McSaleListingDict
from .summary_alpha_loops_fmcsa_carrier_data_mc_sales_api import (
    SummaryAlphaLoopsFmcsaCarrierDataMcSalesApi,
    SummaryAlphaLoopsFmcsaCarrierDataMcSalesApiDict,
)


class McSaleRecord(SdkBaseModel):
    """One carrier-resolved authority-for-sale record (one row per DOT)."""

    dot_number: Optional[int] = UNSET
    mc_numbers: Optional[list[str]] = UNSET
    carrier: Optional[Carrier] = UNSET
    summary: Optional[SummaryAlphaLoopsFmcsaCarrierDataMcSalesApi] = UNSET
    listings: Optional[list[McSaleListing]] = UNSET
    first_seen: OptionalNullable[str] = UNSET
    last_seen: OptionalNullable[str] = UNSET


class McSaleRecordDict(TypedDict):
    dot_number: NotRequired[int]
    mc_numbers: NotRequired[list[str]]
    carrier: NotRequired[CarrierDict]
    summary: NotRequired[SummaryAlphaLoopsFmcsaCarrierDataMcSalesApiDict]
    listings: NotRequired[list[McSaleListingDict]]
    first_seen: NotRequired[str | None]
    last_seen: NotRequired[str | None]
