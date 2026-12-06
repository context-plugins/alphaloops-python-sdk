from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Bipd(SdkBaseModel):
    class_code: OptionalNullable[str] = UNSET
    class_description: OptionalNullable[str] = UNSET
    maximum_dollar_limit: OptionalNullable[int] = UNSET
    underlying_dollar_limit: OptionalNullable[int] = UNSET


class BipdDict(TypedDict):
    class_code: NotRequired[str | None]
    class_description: NotRequired[str | None]
    maximum_dollar_limit: NotRequired[int | None]
    underlying_dollar_limit: NotRequired[int | None]
