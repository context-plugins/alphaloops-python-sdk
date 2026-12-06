from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Growth(SdkBaseModel):
    trucks_added_24m: OptionalNullable[int] = UNSET
    drivers_added_24m: OptionalNullable[int] = UNSET


class GrowthDict(TypedDict):
    trucks_added_24m: NotRequired[int | None]
    drivers_added_24m: NotRequired[int | None]
