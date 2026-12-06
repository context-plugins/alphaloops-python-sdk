from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Pagination(SdkBaseModel):
    page: Optional[int] = UNSET
    limit: Optional[int] = UNSET
    total_results: Optional[int] = UNSET
    total_pages: Optional[int] = UNSET


class PaginationDict(TypedDict):
    page: NotRequired[int]
    limit: NotRequired[int]
    total_results: NotRequired[int]
    total_pages: NotRequired[int]
