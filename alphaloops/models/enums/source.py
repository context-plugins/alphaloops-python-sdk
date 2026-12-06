from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    FACEBOOK_GROUP = "facebook_group"
    FACEBOOK_PAGE = "facebook_page"
    TELEGRAM = "telegram"
    MCXCHANGE = "mcxchange"
    BIZBUYSELL = "bizbuysell"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
