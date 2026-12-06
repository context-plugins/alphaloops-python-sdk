from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_data_field import CustomDataField, CustomDataFieldDict
from .custom_data_record import CustomDataRecord, CustomDataRecordDict
from .unions.pagination_custom_data_collection_response_one_of import (
    PaginationCustomDataCollectionResponseOneOf,
    PaginationCustomDataCollectionResponseOneOfDict,
)


class CustomDataCollectionResponse(SdkBaseModel):
    total_results: Optional[int] = UNSET
    """Page mode only. May be approximate when no filters are applied; exact when filtered."""

    fields: Optional[list[CustomDataField]] = UNSET
    records: Optional[list[CustomDataRecord]] = UNSET
    pagination: Optional[PaginationCustomDataCollectionResponseOneOf] = UNSET
    """Page mode: page/limit/total_results/total_pages. Cursor mode: limit/next_cursor/has_more (next_cursor null when
    done), no totals."""


class CustomDataCollectionResponseDict(TypedDict):
    total_results: NotRequired[int]
    fields: NotRequired[list[CustomDataFieldDict]]
    records: NotRequired[list[CustomDataRecordDict]]
    pagination: NotRequired[PaginationCustomDataCollectionResponseOneOfDict]
