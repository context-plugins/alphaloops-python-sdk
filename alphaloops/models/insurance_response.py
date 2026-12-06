from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .insurance_policy import InsurancePolicy, InsurancePolicyDict
from .pagination import Pagination, PaginationDict


class InsuranceResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    mc_number: Optional[int] = UNSET
    total_policies: Optional[int] = UNSET
    insurance: Optional[list[InsurancePolicy]] = UNSET
    pagination: Optional[Pagination] = UNSET


class InsuranceResponseDict(TypedDict):
    dot_number: NotRequired[str]
    mc_number: NotRequired[int]
    total_policies: NotRequired[int]
    insurance: NotRequired[list[InsurancePolicyDict]]
    pagination: NotRequired[PaginationDict]
