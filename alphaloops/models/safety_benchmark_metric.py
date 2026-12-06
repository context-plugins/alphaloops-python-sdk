from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.direction import DirectionOrStr
from .enums.percentile_source import PercentileSourceOrStr
from .peer_safety_benchmark_metric import PeerSafetyBenchmarkMetric, PeerSafetyBenchmarkMetricDict


class SafetyBenchmarkMetric(SdkBaseModel):
    metric: Optional[str] = UNSET
    label: OptionalNullable[str] = UNSET
    units: OptionalNullable[str] = UNSET
    carrier_value: OptionalNullable[float] = UNSET
    percentile: OptionalNullable[float] = UNSET
    """Oriented so 100 is always best"""

    direction: Optional[DirectionOrStr] = UNSET
    """Orientation of the RAW value"""

    scored: Optional[bool] = UNSET
    """Whether this metric feeds the overall peer percentile"""

    percentile_source: OptionalNullable[PercentileSourceOrStr] = UNSET
    """precomputed = the pipeline’s own number (canonical lenses, matches the grade); interpolated = placed inside the
    lens’s quantile distribution"""

    peer: OptionalNullable[PeerSafetyBenchmarkMetric] = UNSET


class SafetyBenchmarkMetricDict(TypedDict):
    metric: NotRequired[str]
    label: NotRequired[str | None]
    units: NotRequired[str | None]
    carrier_value: NotRequired[float | None]
    percentile: NotRequired[float | None]
    direction: NotRequired[DirectionOrStr]
    scored: NotRequired[bool]
    percentile_source: NotRequired[PercentileSourceOrStr | None]
    peer: NotRequired[PeerSafetyBenchmarkMetricDict | None]
