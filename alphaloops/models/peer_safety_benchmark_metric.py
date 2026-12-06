from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .boxplot import Boxplot, BoxplotDict


class PeerSafetyBenchmarkMetric(SdkBaseModel):
    n: OptionalNullable[int] = UNSET
    median: OptionalNullable[float] = UNSET
    boxplot: OptionalNullable[Boxplot] = UNSET


class PeerSafetyBenchmarkMetricDict(TypedDict):
    n: NotRequired[int | None]
    median: NotRequired[float | None]
    boxplot: NotRequired[BoxplotDict | None]
