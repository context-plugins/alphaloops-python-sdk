from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pagination import Pagination, PaginationDict


class CarrierQueryResponse(SdkBaseModel):
    total_results: Optional[int] = UNSET
    results: Optional[list[dict[str, Any]]] = UNSET
    """Carrier objects projected to the requested fields (or default fields when fields is omitted). When a geo-radius
    filter is used, each result includes distance_miles."""

    pagination: Optional[Pagination] = UNSET


class CarrierQueryResponseDict(TypedDict):
    total_results: NotRequired[int]
    results: NotRequired[list[dict[str, Any]]]
    pagination: NotRequired[PaginationDict]
