from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .similar_carrier import SimilarCarrier, SimilarCarrierDict


class SimilarResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    similar_carriers: Optional[list[SimilarCarrier]] = UNSET


class SimilarResponseDict(TypedDict):
    dot_number: NotRequired[str]
    similar_carriers: NotRequired[list[SimilarCarrierDict]]
