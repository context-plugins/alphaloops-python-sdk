from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.kind import KindOrStr


class PeerGroupDef(SdkBaseModel):
    group_type: Optional[str] = UNSET
    """Value accepted by the peer_group parameter"""

    label: Optional[str] = UNSET
    kind: Optional[KindOrStr] = UNSET
    axes: Optional[list[str]] = UNSET
    precomputed: Optional[bool] = UNSET
    """true for the 5 lenses whose percentiles the pipeline scores directly"""


class PeerGroupDefDict(TypedDict):
    group_type: NotRequired[str]
    label: NotRequired[str]
    kind: NotRequired[KindOrStr]
    axes: NotRequired[list[str]]
    precomputed: NotRequired[bool]
