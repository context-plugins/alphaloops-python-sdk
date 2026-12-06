from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1ContactsSearchResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    dot_number: Optional[str] = UNSET
    message: Optional[str] = UNSET
    retry_after: Optional[int] = UNSET


class V1ContactsSearchResponseDict(TypedDict):
    status: NotRequired[str]
    dot_number: NotRequired[str]
    message: NotRequired[str]
    retry_after: NotRequired[int]
