from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Flags(SdkBaseModel):
    low_sample: Optional[bool] = UNSET
    litigation_notes: Optional[list[str]] = UNSET
    data_limitations: Optional[list[str]] = UNSET


class FlagsDict(TypedDict):
    low_sample: NotRequired[bool]
    litigation_notes: NotRequired[list[str]]
    data_limitations: NotRequired[list[str]]
