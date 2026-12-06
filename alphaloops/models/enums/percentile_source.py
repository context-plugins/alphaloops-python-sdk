from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PercentileSource(str, Enum):
    """precomputed = the pipeline’s own number (canonical lenses, matches the grade); interpolated = placed inside the
    lens’s quantile distribution"""

    PRECOMPUTED = "precomputed"
    INTERPOLATED = "interpolated"

    __str__ = str.__str__


PercentileSourceOrStr: TypeAlias = Annotated[PercentileSource | str, open_enum_validator(PercentileSource)]
