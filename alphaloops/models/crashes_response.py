from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crash import Crash, CrashDict
from .pagination import Pagination, PaginationDict


class CrashesResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total_crashes: Optional[int] = UNSET
    crashes: Optional[list[Crash]] = UNSET
    pagination: Optional[Pagination] = UNSET


class CrashesResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total_crashes: NotRequired[int]
    crashes: NotRequired[list[CrashDict]]
    pagination: NotRequired[PaginationDict]
