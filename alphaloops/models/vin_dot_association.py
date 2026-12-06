from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class VinDotAssociation(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    last_seen: Optional[Date] = UNSET
    inspection_count: Optional[int] = UNSET


class VinDotAssociationDict(TypedDict):
    dot_number: NotRequired[str]
    last_seen: NotRequired[Date]
    inspection_count: NotRequired[int]
