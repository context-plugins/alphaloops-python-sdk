from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Carrier(SdkBaseModel):
    legal_name: OptionalNullable[str] = UNSET
    dba_name: OptionalNullable[str] = UNSET
    state: OptionalNullable[str] = UNSET
    city: OptionalNullable[str] = UNSET
    phone: OptionalNullable[str] = UNSET
    email: OptionalNullable[str] = UNSET
    officers: Optional[list[str]] = UNSET


class CarrierDict(TypedDict):
    legal_name: NotRequired[str | None]
    dba_name: NotRequired[str | None]
    state: NotRequired[str | None]
    city: NotRequired[str | None]
    phone: NotRequired[str | None]
    email: NotRequired[str | None]
    officers: NotRequired[list[str]]
