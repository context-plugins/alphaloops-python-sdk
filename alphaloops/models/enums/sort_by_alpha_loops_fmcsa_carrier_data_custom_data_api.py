from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByAlphaLoopsFmcsaCarrierDataCustomDataApi(str, Enum):
    UPDATED_AT = "updated_at"
    DOT_NUMBER = "dot_number"

    __str__ = str.__str__


SortByAlphaLoopsFmcsaCarrierDataCustomDataApiOrStr: TypeAlias = Annotated[
    SortByAlphaLoopsFmcsaCarrierDataCustomDataApi | str,
    open_enum_validator(SortByAlphaLoopsFmcsaCarrierDataCustomDataApi),
]
