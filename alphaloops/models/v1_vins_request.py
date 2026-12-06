from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class V1VinsRequest(SdkBaseModel):
    vins: list[str]
    """Array of VINs to look up (max 100)"""


class V1VinsRequestDict(TypedDict):
    vins: list[str]
