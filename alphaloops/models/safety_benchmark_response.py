from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, SdkBaseModel
from .carrier_safety_benchmark_response import CarrierSafetyBenchmarkResponse, CarrierSafetyBenchmarkResponseDict
from .categories import Categories, CategoriesDict
from .flags import Flags, FlagsDict
from .overall import Overall, OverallDict
from .resolved_peer_group import ResolvedPeerGroup, ResolvedPeerGroupDict
from .safety_benchmark_metric import SafetyBenchmarkMetric, SafetyBenchmarkMetricDict
from .safety_benchmark_violation import SafetyBenchmarkViolation, SafetyBenchmarkViolationDict


class SafetyBenchmarkResponse(SdkBaseModel):
    dot_number: Optional[int] = UNSET
    as_of: OptionalNullable[Date] = UNSET
    """Weekly data vintage"""

    carrier: Optional[CarrierSafetyBenchmarkResponse] = UNSET
    peer_group: Optional[ResolvedPeerGroup] = UNSET
    """The peer frame the comparison was placed in."""

    overall: Optional[Overall] = UNSET
    """FIXED — computed against the canonical peer model; never moves with peer_group"""

    categories: Optional[dict[str, Categories]] = UNSET
    """Key set is whatever the pipeline emitted — do not hardcode it"""

    metrics: Optional[list[SafetyBenchmarkMetric]] = UNSET
    violations: Optional[list[SafetyBenchmarkViolation]] = UNSET
    violations_truncated: Optional[bool] = UNSET
    flags: Optional[Flags] = UNSET


class SafetyBenchmarkResponseDict(TypedDict):
    dot_number: NotRequired[int]
    as_of: NotRequired[Date | None]
    carrier: NotRequired[CarrierSafetyBenchmarkResponseDict]
    peer_group: NotRequired[ResolvedPeerGroupDict]
    overall: NotRequired[OverallDict]
    categories: NotRequired[dict[str, CategoriesDict]]
    metrics: NotRequired[list[SafetyBenchmarkMetricDict]]
    violations: NotRequired[list[SafetyBenchmarkViolationDict]]
    violations_truncated: NotRequired[bool]
    flags: NotRequired[FlagsDict]
