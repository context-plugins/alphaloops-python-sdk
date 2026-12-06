from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .for_sale import ForSale, ForSaleDict
from .most_recent import MostRecent, MostRecentDict


class VinResult(SdkBaseModel):
    vin: Optional[str] = UNSET
    found: Optional[bool] = UNSET
    inspection_count: Optional[int] = UNSET
    most_recent: OptionalNullable[MostRecent] = UNSET
    dots_associated: Optional[list[str]] = UNSET
    inspections: Optional[list[dict[str, Any]]] = UNSET
    for_sale: Optional[ForSale] = UNSET


class VinResultDict(TypedDict):
    vin: NotRequired[str]
    found: NotRequired[bool]
    inspection_count: NotRequired[int]
    most_recent: NotRequired[MostRecentDict | None]
    dots_associated: NotRequired[list[str]]
    inspections: NotRequired[list[dict[str, Any]]]
    for_sale: NotRequired[ForSaleDict]
