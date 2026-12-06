from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .mc_sale import McSale, McSaleDict


class McSalesResponse(SdkBaseModel):
    dot_number: Optional[int] = UNSET
    found: Optional[bool] = UNSET
    mc_sale: OptionalNullable[McSale] = UNSET


class McSalesResponseDict(TypedDict):
    dot_number: NotRequired[int]
    found: NotRequired[bool]
    mc_sale: NotRequired[McSaleDict | None]
