from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mc_sale_record import McSaleRecord, McSaleRecordDict
from .pagination import Pagination, PaginationDict


class McSalesCollectionResponse(SdkBaseModel):
    total_results: Optional[int] = UNSET
    mc_sales: Optional[list[McSaleRecord]] = UNSET
    pagination: Optional[Pagination] = UNSET


class McSalesCollectionResponseDict(TypedDict):
    total_results: NotRequired[int]
    mc_sales: NotRequired[list[McSaleRecordDict]]
    pagination: NotRequired[PaginationDict]
