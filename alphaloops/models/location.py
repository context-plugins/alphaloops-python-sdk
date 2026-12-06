from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Location(SdkBaseModel):
    city: OptionalNullable[str] = UNSET
    state: OptionalNullable[str] = UNSET


class LocationDict(TypedDict):
    city: NotRequired[str | None]
    state: NotRequired[str | None]
