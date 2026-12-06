from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class GvwrClasses(SdkBaseModel):
    class_1: OptionalNullable[int] = UNSET
    class_2: OptionalNullable[int] = UNSET
    class_3: OptionalNullable[int] = UNSET
    class_4: OptionalNullable[int] = UNSET
    class_5: OptionalNullable[int] = UNSET
    class_6: OptionalNullable[int] = UNSET
    class_7: OptionalNullable[int] = UNSET
    class_8: OptionalNullable[int] = UNSET


class GvwrClassesDict(TypedDict):
    class_1: NotRequired[int | None]
    class_2: NotRequired[int | None]
    class_3: NotRequired[int | None]
    class_4: NotRequired[int | None]
    class_5: NotRequired[int | None]
    class_6: NotRequired[int | None]
    class_7: NotRequired[int | None]
    class_8: NotRequired[int | None]
