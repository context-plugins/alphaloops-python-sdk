from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .carrier_safety_benchmark_violation import CarrierSafetyBenchmarkViolation, CarrierSafetyBenchmarkViolationDict
from .peer import Peer, PeerDict


class SafetyBenchmarkViolation(SdkBaseModel):
    """One violation family, carrier side vs peer side. Sorted worst over_index first."""

    unit: OptionalNullable[str] = UNSET
    unit_id: Optional[str] = UNSET
    family: OptionalNullable[str] = UNSET
    basic: OptionalNullable[str] = UNSET
    """FMCSA BASIC category"""

    severity: OptionalNullable[float] = UNSET
    eligible_denominator: Optional[bool] = UNSET
    """true when both sides used the eligible-inspection denominator (vehicle-condition families are only citable at
    CVSA levels 1/2/5)"""

    carrier: Optional[CarrierSafetyBenchmarkViolation] = UNSET
    peer: OptionalNullable[Peer] = UNSET
    """null when the lens resolves no bucket for this family"""

    over_index: OptionalNullable[float] = UNSET
    """carrier rate ÷ peer rate: 1.0 = at peer, 2.0 = double. Always computed from matched denominators; null when the
    peer side is missing."""


class SafetyBenchmarkViolationDict(TypedDict):
    unit: NotRequired[str | None]
    unit_id: NotRequired[str]
    family: NotRequired[str | None]
    basic: NotRequired[str | None]
    severity: NotRequired[float | None]
    eligible_denominator: NotRequired[bool]
    carrier: NotRequired[CarrierSafetyBenchmarkViolationDict]
    peer: NotRequired[PeerDict | None]
    over_index: NotRequired[float | None]
