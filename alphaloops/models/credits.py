from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Credits(SdkBaseModel):
    remaining: Optional[int] = UNSET
    total: Optional[int] = UNSET
    used: Optional[int] = UNSET


class CreditsDict(TypedDict):
    remaining: NotRequired[int]
    total: NotRequired[int]
    used: NotRequired[int]
