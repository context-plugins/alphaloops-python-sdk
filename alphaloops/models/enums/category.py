from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Category(str, Enum):
    CONTACT = "contact"
    ADDRESS = "address"
    FLEET = "fleet"
    OPERATIONS = "operations"
    AUTHORITY = "authority"
    PEOPLE = "people"

    __str__ = str.__str__


CategoryOrStr: TypeAlias = Annotated[Category | str, open_enum_validator(Category)]
