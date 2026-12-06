from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class McSaleListingAuthority(SdkBaseModel):
    """Authority details extracted from the post text — the SELLER’S CLAIMS, not FMCSA records; cross-check against
    /authority."""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    status: OptionalNullable[str] = UNSET
    state: OptionalNullable[str] = UNSET
    mc_number: OptionalNullable[str] = UNSET
    dot_number: OptionalNullable[str] = UNSET
    granted_date: OptionalNullable[str] = UNSET
    granted_date_precision: OptionalNullable[str] = UNSET
    """one of exact | month | year | age — "age" dates are back-computed and ±1 year"""

    reinstated_date: OptionalNullable[str] = UNSET
    ein_disclosed: Optional[bool] = UNSET


class McSaleListingAuthorityDict(TypedDict):
    type_: NotRequired[str | None]
    status: NotRequired[str | None]
    state: NotRequired[str | None]
    mc_number: NotRequired[str | None]
    dot_number: NotRequired[str | None]
    granted_date: NotRequired[str | None]
    granted_date_precision: NotRequired[str | None]
    reinstated_date: NotRequired[str | None]
    ein_disclosed: NotRequired[bool]
