from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, SdkBaseModel
from .bipd import Bipd, BipdDict
from .form import Form, FormDict
from .insurance_type import InsuranceType, InsuranceTypeDict


class InsurancePolicy(SdkBaseModel):
    id: Optional[int] = UNSET
    docket_number: Optional[str] = UNSET
    dot_number: Optional[str] = UNSET
    mc_number: OptionalNullable[int] = UNSET
    insurance_type: Optional[InsuranceType] = UNSET
    bipd: Optional[Bipd] = UNSET
    policy_number: OptionalNullable[str] = UNSET
    effective_date: Optional[Date] = UNSET
    form: Optional[Form] = UNSET
    insurance_company_name: Optional[str] = UNSET


class InsurancePolicyDict(TypedDict):
    id: NotRequired[int]
    docket_number: NotRequired[str]
    dot_number: NotRequired[str]
    mc_number: NotRequired[int | None]
    insurance_type: NotRequired[InsuranceTypeDict]
    bipd: NotRequired[BipdDict]
    policy_number: NotRequired[str | None]
    effective_date: NotRequired[Date]
    form: NotRequired[FormDict]
    insurance_company_name: NotRequired[str]
