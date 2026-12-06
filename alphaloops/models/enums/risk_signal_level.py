from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RiskSignalLevel(str, Enum):
    """Derived severity for a single signal category."""

    HIGH = "high"
    MEDIUM = "medium"
    CLEAR = "clear"
    UNKNOWN = "unknown"

    __str__ = str.__str__


RiskSignalLevelOrStr: TypeAlias = Annotated[RiskSignalLevel | str, open_enum_validator(RiskSignalLevel)]
