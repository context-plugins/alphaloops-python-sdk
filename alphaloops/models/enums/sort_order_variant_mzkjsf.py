from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrderVariantMzkjsf(str, Enum):
    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


SortOrderVariantMzkjsfOrStr: TypeAlias = Annotated[
    SortOrderVariantMzkjsf | str, open_enum_validator(SortOrderVariantMzkjsf)
]
