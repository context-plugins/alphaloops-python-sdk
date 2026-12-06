from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..pagination import Pagination, PaginationDict
from ..pagination_custom_data_collection_response import (
    PaginationCustomDataCollectionResponse,
    PaginationCustomDataCollectionResponseDict,
)

PaginationCustomDataCollectionResponseOneOf: TypeAlias = Annotated[
    Pagination | PaginationCustomDataCollectionResponse | Unknown, Field(union_mode="left_to_right")
]
"""Page mode: page/limit/total_results/total_pages. Cursor mode: limit/next_cursor/has_more (next_cursor null when
done), no totals."""

PaginationCustomDataCollectionResponseOneOfDict: TypeAlias = PaginationDict | PaginationCustomDataCollectionResponseDict
