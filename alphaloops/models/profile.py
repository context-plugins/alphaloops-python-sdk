from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Profile(SdkBaseModel):
    network: Optional[str] = UNSET
    url: Optional[str] = UNSET


class ProfileDict(TypedDict):
    network: NotRequired[str]
    url: NotRequired[str]
