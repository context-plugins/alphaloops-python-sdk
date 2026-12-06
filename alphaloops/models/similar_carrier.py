from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class SimilarCarrier(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    legal_name: Optional[str] = UNSET
    state: OptionalNullable[str] = UNSET
    power_units: OptionalNullable[int] = UNSET
    similarity_score: Optional[float] = UNSET


class SimilarCarrierDict(TypedDict):
    dot_number: NotRequired[str]
    legal_name: NotRequired[str]
    state: NotRequired[str | None]
    power_units: NotRequired[int | None]
    similarity_score: NotRequired[float]
