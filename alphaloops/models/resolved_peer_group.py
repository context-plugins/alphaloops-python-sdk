from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ResolvedPeerGroup(SdkBaseModel):
    """The peer frame the comparison was placed in."""

    group_type: Optional[str] = UNSET
    label: Optional[str] = UNSET
    peer_key: OptionalNullable[str] = UNSET
    """The carrier’s bucket within the lens; null when unresolvable"""

    n: OptionalNullable[int] = UNSET
    """Bucket size"""

    reliable: Optional[bool] = UNSET
    """n >= 384; thin buckets are returned flagged, never hidden"""

    available: Optional[bool] = UNSET
    """false when the carrier’s profile is missing an axis this lens needs — the fixed grade still returns, only the
    comparison is omitted"""


class ResolvedPeerGroupDict(TypedDict):
    group_type: NotRequired[str]
    label: NotRequired[str]
    peer_key: NotRequired[str | None]
    n: NotRequired[int | None]
    reliable: NotRequired[bool]
    available: NotRequired[bool]
