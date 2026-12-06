from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pagination import Pagination, PaginationDict
from .violation import Violation, ViolationDict


class ViolationsResponse(SdkBaseModel):
    inspection_id: Optional[str] = UNSET
    total_violations: Optional[int] = UNSET
    violations: Optional[list[Violation]] = UNSET
    pagination: Optional[Pagination] = UNSET


class ViolationsResponseDict(TypedDict):
    inspection_id: NotRequired[str]
    total_violations: NotRequired[int]
    violations: NotRequired[list[ViolationDict]]
    pagination: NotRequired[PaginationDict]
