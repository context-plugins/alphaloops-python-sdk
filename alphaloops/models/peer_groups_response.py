from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .peer_group_def import PeerGroupDef, PeerGroupDefDict


class PeerGroupsResponse(SdkBaseModel):
    peer_groups: Optional[list[PeerGroupDef]] = UNSET
    total: Optional[int] = UNSET
    reliable_min_n: Optional[int] = UNSET
    """Bucket size below which a comparison is flagged low_sample (±5% at 95% CI)"""


class PeerGroupsResponseDict(TypedDict):
    peer_groups: NotRequired[list[PeerGroupDefDict]]
    total: NotRequired[int]
    reliable_min_n: NotRequired[int]
