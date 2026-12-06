from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vin_dot_association import VinDotAssociation, VinDotAssociationDict
from .vin_location import VinLocation, VinLocationDict


class VinInspectionResponse(SdkBaseModel):
    vin: Optional[str] = UNSET
    inspection_count: Optional[int] = UNSET
    sample_size: Optional[int] = UNSET
    truncated: Optional[bool] = UNSET
    """True when capped at 5,000 inspections; aggregations are over the returned sample."""

    dot_numbers: Optional[list[VinDotAssociation]] = UNSET
    locations: Optional[list[VinLocation]] = UNSET


class VinInspectionResponseDict(TypedDict):
    vin: NotRequired[str]
    inspection_count: NotRequired[int]
    sample_size: NotRequired[int]
    truncated: NotRequired[bool]
    dot_numbers: NotRequired[list[VinDotAssociationDict]]
    locations: NotRequired[list[VinLocationDict]]
