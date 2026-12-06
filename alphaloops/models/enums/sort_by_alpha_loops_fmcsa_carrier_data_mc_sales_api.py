from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByAlphaLoopsFmcsaCarrierDataMcSalesApi(str, Enum):
    UPDATED_AT = "updated_at"
    CREATED_AT = "created_at"
    MAX_CONFIDENCE = "max_confidence"
    OCCURRENCE_COUNT = "occurrence_count"

    __str__ = str.__str__


SortByAlphaLoopsFmcsaCarrierDataMcSalesApiOrStr: TypeAlias = Annotated[
    SortByAlphaLoopsFmcsaCarrierDataMcSalesApi | str, open_enum_validator(SortByAlphaLoopsFmcsaCarrierDataMcSalesApi)
]
