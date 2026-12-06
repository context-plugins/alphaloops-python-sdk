from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inspection import Inspection, InspectionDict


class InspectionsResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total_inspections: Optional[int] = UNSET
    inspections: Optional[list[Inspection]] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    total_results: Optional[int] = UNSET


class InspectionsResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total_inspections: NotRequired[int]
    inspections: NotRequired[list[InspectionDict]]
    limit: NotRequired[int]
    offset: NotRequired[int]
    total_results: NotRequired[int]
