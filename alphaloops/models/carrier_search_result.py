from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class CarrierSearchResult(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    legal_name: Optional[str] = UNSET
    dba_name: OptionalNullable[str] = UNSET
    physical_city: Optional[str] = UNSET
    physical_state: Optional[str] = UNSET
    confidence: Optional[float] = UNSET
    """Match confidence score 0.0–1.0"""


class CarrierSearchResultDict(TypedDict):
    dot_number: NotRequired[str]
    legal_name: NotRequired[str]
    dba_name: NotRequired[str | None]
    physical_city: NotRequired[str]
    physical_state: NotRequired[str]
    confidence: NotRequired[float]
