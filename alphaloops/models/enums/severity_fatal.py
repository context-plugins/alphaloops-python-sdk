from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeverityFatal(str, Enum):
    FATAL = "FATAL"
    INJURY = "INJURY"
    TOW = "TOW"
    PROPERTY_DAMAGE = "PROPERTY_DAMAGE"

    __str__ = str.__str__


SeverityFatalOrStr: TypeAlias = Annotated[SeverityFatal | str, open_enum_validator(SeverityFatal)]
