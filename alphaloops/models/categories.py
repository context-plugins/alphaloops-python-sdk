from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Categories(SdkBaseModel):
    score: OptionalNullable[float] = UNSET
    grade: OptionalNullable[str] = UNSET
    method: OptionalNullable[str] = UNSET


class CategoriesDict(TypedDict):
    score: NotRequired[float | None]
    grade: NotRequired[str | None]
    method: NotRequired[str | None]
