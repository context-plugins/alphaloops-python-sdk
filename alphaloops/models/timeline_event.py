from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, SdkBaseModel
from .enums.category import CategoryOrStr
from .unions.id import Id, IdDict


class TimelineEvent(SdkBaseModel):
    id: Optional[Id] = UNSET
    dot_number: Optional[str] = UNSET
    detected_at: Optional[Date] = UNSET
    category: Optional[CategoryOrStr] = UNSET
    event_type: Optional[str] = UNSET
    headline: Optional[str] = UNSET
    field_name: OptionalNullable[str] = UNSET
    old_value: OptionalNullable[str] = UNSET
    new_value: OptionalNullable[str] = UNSET
    metadata: OptionalNullable[dict[str, Any]] = UNSET
    source: Optional[str] = UNSET


class TimelineEventDict(TypedDict):
    id: NotRequired[IdDict]
    dot_number: NotRequired[str]
    detected_at: NotRequired[Date]
    category: NotRequired[CategoryOrStr]
    event_type: NotRequired[str]
    headline: NotRequired[str]
    field_name: NotRequired[str | None]
    old_value: NotRequired[str | None]
    new_value: NotRequired[str | None]
    metadata: NotRequired[dict[str, Any] | None]
    source: NotRequired[str]
