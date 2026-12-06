from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Trailer(SdkBaseModel):
    vin: Optional[str] = UNSET
    dot_number: Optional[str] = UNSET
    manufacturer: Optional[str] = UNSET
    model_year: Optional[int] = UNSET
    trailer_type: Optional[str] = UNSET
    reefer: Optional[bool] = UNSET
    license_plate: Optional[str] = UNSET


class TrailerDict(TypedDict):
    vin: NotRequired[str]
    dot_number: NotRequired[str]
    manufacturer: NotRequired[str]
    model_year: NotRequired[int]
    trailer_type: NotRequired[str]
    reefer: NotRequired[bool]
    license_plate: NotRequired[str]
