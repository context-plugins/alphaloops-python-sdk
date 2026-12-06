from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Violation(SdkBaseModel):
    violation_code: Optional[str] = UNSET
    description: Optional[str] = UNSET
    oos: Optional[bool] = UNSET
    unit_type: Optional[str] = UNSET
    basic_category: Optional[str] = UNSET


class ViolationDict(TypedDict):
    violation_code: NotRequired[str]
    description: NotRequired[str]
    oos: NotRequired[bool]
    unit_type: NotRequired[str]
    basic_category: NotRequired[str]
