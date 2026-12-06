from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EquipmentType(str, Enum):
    TRUCK = "truck"
    TRAILER = "trailer"

    __str__ = str.__str__


EquipmentTypeOrStr: TypeAlias = Annotated[EquipmentType | str, open_enum_validator(EquipmentType)]
