from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_data_record import CustomDataRecord, CustomDataRecordDict


class CustomDataLookupResponse(SdkBaseModel):
    requested_count: Optional[int] = UNSET
    """After deduplication"""

    found_count: Optional[int] = UNSET
    records: Optional[list[CustomDataRecord]] = UNSET
    missing_dot_numbers: Optional[list[str]] = UNSET
    """Requested DOTs with no record, echoed as requested"""


class CustomDataLookupResponseDict(TypedDict):
    requested_count: NotRequired[int]
    found_count: NotRequired[int]
    records: NotRequired[list[CustomDataRecordDict]]
    missing_dot_numbers: NotRequired[list[str]]
