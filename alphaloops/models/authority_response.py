from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authority_record import AuthorityRecord, AuthorityRecordDict


class AuthorityResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total_records: Optional[int] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    authority_history: Optional[list[AuthorityRecord]] = UNSET


class AuthorityResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total_records: NotRequired[int]
    limit: NotRequired[int]
    offset: NotRequired[int]
    authority_history: NotRequired[list[AuthorityRecordDict]]
