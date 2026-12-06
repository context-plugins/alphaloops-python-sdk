from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .carrier_search_result import CarrierSearchResult, CarrierSearchResultDict
from .pagination import Pagination, PaginationDict


class CarrierSearchResponse(SdkBaseModel):
    total_results: Optional[int] = UNSET
    results: Optional[list[CarrierSearchResult]] = UNSET
    pagination: Optional[Pagination] = UNSET


class CarrierSearchResponseDict(TypedDict):
    total_results: NotRequired[int]
    results: NotRequired[list[CarrierSearchResultDict]]
    pagination: NotRequired[PaginationDict]
