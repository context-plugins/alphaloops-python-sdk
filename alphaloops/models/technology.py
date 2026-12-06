from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Technology(SdkBaseModel):
    telematics: OptionalNullable[list[str]] = UNSET
    tms: OptionalNullable[list[str]] = UNSET
    fuel_card: OptionalNullable[list[str]] = UNSET


class TechnologyDict(TypedDict):
    telematics: NotRequired[list[str] | None]
    tms: NotRequired[list[str] | None]
    fuel_card: NotRequired[list[str] | None]
