from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Peer(SdkBaseModel):
    """null when the lens resolves no bucket for this family"""

    rate_per_1k: OptionalNullable[float] = UNSET
    rate_per_1k_eligible: OptionalNullable[float] = UNSET
    oos_pct: OptionalNullable[float] = UNSET
    group_carriers: OptionalNullable[int] = UNSET
    group_inspections: OptionalNullable[int] = UNSET
    low_sample: Optional[bool] = UNSET
    q_rate_per_1k: OptionalNullable[list[float]] = UNSET
    q_starts: OptionalNullable[list[str]] = UNSET


class PeerDict(TypedDict):
    rate_per_1k: NotRequired[float | None]
    rate_per_1k_eligible: NotRequired[float | None]
    oos_pct: NotRequired[float | None]
    group_carriers: NotRequired[int | None]
    group_inspections: NotRequired[int | None]
    low_sample: NotRequired[bool]
    q_rate_per_1k: NotRequired[list[float] | None]
    q_starts: NotRequired[list[str] | None]
