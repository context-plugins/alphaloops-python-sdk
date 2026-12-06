from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InsuranceType(SdkBaseModel):
    code: Optional[str] = UNSET
    description: Optional[str] = UNSET


class InsuranceTypeDict(TypedDict):
    code: NotRequired[str]
    description: NotRequired[str]
