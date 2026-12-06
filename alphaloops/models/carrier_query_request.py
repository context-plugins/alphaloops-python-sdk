from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sort_order import SortOrder, SortOrderOrStr


class CarrierQueryRequest(SdkBaseModel):
    """Filter body for POST /v1/carriers/query. All fields optional."""

    include: Optional[dict[str, Any]] = UNSET
    """Filter conditions to include. Supports scalar equality, arrays, range objects ({ min, max }), and a location
    object ({ latitude, longitude, radius_miles })."""

    exclude: Optional[dict[str, Any]] = UNSET
    """Filter conditions to exclude (same shape as include)."""

    fields: Optional[list[str]] = UNSET
    """Fields to return on each result (e.g. ["dot_number", "legal_name", "power_units"])."""

    sort_by: Optional[str] = UNSET
    """Sort field: power_units, drivers, date_added, safety_rating, annual_revenue, distance, etc."""

    sort_order: SortOrderOrStr = SortOrder.DESC
    limit: int = 25
    page: int = 1


class CarrierQueryRequestDict(TypedDict):
    include: NotRequired[dict[str, Any]]
    exclude: NotRequired[dict[str, Any]]
    fields: NotRequired[list[str]]
    sort_by: NotRequired[str]
    sort_order: NotRequired[SortOrderOrStr]
    limit: NotRequired[int]
    page: NotRequired[int]
