from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ForSale(SdkBaseModel):
    listed: Optional[bool] = UNSET
    as_truck: OptionalNullable[dict[str, Any]] = UNSET
    as_trailer: OptionalNullable[dict[str, Any]] = UNSET


class ForSaleDict(TypedDict):
    listed: NotRequired[bool]
    as_truck: NotRequired[dict[str, Any] | None]
    as_trailer: NotRequired[dict[str, Any] | None]
