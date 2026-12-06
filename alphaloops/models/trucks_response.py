from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .truck import Truck, TruckDict


class TrucksResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total_trucks: Optional[int] = UNSET
    trucks: Optional[list[Truck]] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    total_results: Optional[int] = UNSET


class TrucksResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total_trucks: NotRequired[int]
    trucks: NotRequired[list[TruckDict]]
    limit: NotRequired[int]
    offset: NotRequired[int]
    total_results: NotRequired[int]
