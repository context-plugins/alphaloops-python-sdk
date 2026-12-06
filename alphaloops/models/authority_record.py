from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class AuthorityRecord(SdkBaseModel):
    docket_number: Optional[str] = UNSET
    sub_number: Optional[str] = UNSET
    authority_type: Optional[str] = UNSET
    original_action: Optional[str] = UNSET
    original_served_date: Optional[Date] = UNSET
    disposition_action: Optional[str] = UNSET
    disposition_decided_date: Optional[Date] = UNSET
    disposition_served_date: Optional[Date] = UNSET


class AuthorityRecordDict(TypedDict):
    docket_number: NotRequired[str]
    sub_number: NotRequired[str]
    authority_type: NotRequired[str]
    original_action: NotRequired[str]
    original_served_date: NotRequired[Date]
    disposition_action: NotRequired[str]
    disposition_decided_date: NotRequired[Date]
    disposition_served_date: NotRequired[Date]
