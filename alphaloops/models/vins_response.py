from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vin_result import VinResult, VinResultDict


class VinsResponse(SdkBaseModel):
    requested: Optional[int] = UNSET
    """Unique VIN count after normalization"""

    results: Optional[list[VinResult]] = UNSET


class VinsResponseDict(TypedDict):
    requested: NotRequired[int]
    results: NotRequired[list[VinResultDict]]
