from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class PaginationCustomDataCollectionResponse(SdkBaseModel):
    limit: Optional[int] = UNSET
    next_cursor: OptionalNullable[str] = UNSET
    """Pass as ?cursor= for the next page; null when the export is complete"""

    has_more: Optional[bool] = UNSET


class PaginationCustomDataCollectionResponseDict(TypedDict):
    limit: NotRequired[int]
    next_cursor: NotRequired[str | None]
    has_more: NotRequired[bool]
