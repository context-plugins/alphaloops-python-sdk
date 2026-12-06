from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class McSaleListingAssets(SdkBaseModel):
    """What the seller says is included. Booleans are tri-state: null means the post didn’t mention it."""

    highway_setup: OptionalNullable[bool] = UNSET
    amazon_status: OptionalNullable[str] = UNSET
    """Live | Suspended | Not Applicable | null"""

    bank_name: OptionalNullable[str] = UNSET
    factoring_name: OptionalNullable[str] = UNSET
    insurer: OptionalNullable[str] = UNSET
    insurance_limit_k: OptionalNullable[float] = UNSET
    fleet_size: OptionalNullable[int] = UNSET
    email_included: OptionalNullable[bool] = UNSET
    phone_included: OptionalNullable[bool] = UNSET


class McSaleListingAssetsDict(TypedDict):
    highway_setup: NotRequired[bool | None]
    amazon_status: NotRequired[str | None]
    bank_name: NotRequired[str | None]
    factoring_name: NotRequired[str | None]
    insurer: NotRequired[str | None]
    insurance_limit_k: NotRequired[float | None]
    fleet_size: NotRequired[int | None]
    email_included: NotRequired[bool | None]
    phone_included: NotRequired[bool | None]
