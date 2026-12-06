from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ConnectionNode(SdkBaseModel):
    id: Optional[str] = UNSET
    """DOT number"""

    label: Optional[str] = UNSET
    state: OptionalNullable[str] = UNSET
    city: OptionalNullable[str] = UNSET
    is_focal: Optional[bool] = Field(default=UNSET, alias="isFocal")
    """True for the queried carrier"""


class ConnectionNodeDict(TypedDict):
    id: NotRequired[str]
    label: NotRequired[str]
    state: NotRequired[str | None]
    city: NotRequired[str | None]
    is_focal: NotRequired[bool]
