from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trailer import Trailer, TrailerDict


class TrailersResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total_trailers: Optional[int] = UNSET
    trailers: Optional[list[Trailer]] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    total_results: Optional[int] = UNSET


class TrailersResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total_trailers: NotRequired[int]
    trailers: NotRequired[list[TrailerDict]]
    limit: NotRequired[int]
    offset: NotRequired[int]
    total_results: NotRequired[int]
