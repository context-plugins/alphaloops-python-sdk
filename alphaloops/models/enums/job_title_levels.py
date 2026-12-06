from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobTitleLevels(str, Enum):
    VP = "vp"
    DIRECTOR = "director"
    MANAGER = "manager"
    C_SUITE = "c_suite"

    __str__ = str.__str__


JobTitleLevelsOrStr: TypeAlias = Annotated[JobTitleLevels | str, open_enum_validator(JobTitleLevels)]
