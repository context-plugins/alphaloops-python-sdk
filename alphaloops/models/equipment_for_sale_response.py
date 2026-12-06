from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .equipment_for_sale_item import EquipmentForSaleItem, EquipmentForSaleItemDict
from .pagination import Pagination, PaginationDict


class EquipmentForSaleResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total_listings: Optional[int] = UNSET
    equipment: Optional[list[EquipmentForSaleItem]] = UNSET
    pagination: Optional[Pagination] = UNSET


class EquipmentForSaleResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total_listings: NotRequired[int]
    equipment: NotRequired[list[EquipmentForSaleItemDict]]
    pagination: NotRequired[PaginationDict]
