from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceIntegration(str, Enum):
    """Present when enabled"""

    SALESFORCE = "salesforce"
    HUBSPOT = "hubspot"

    __str__ = str.__str__


SourceIntegrationOrStr: TypeAlias = Annotated[SourceIntegration | str, open_enum_validator(SourceIntegration)]
