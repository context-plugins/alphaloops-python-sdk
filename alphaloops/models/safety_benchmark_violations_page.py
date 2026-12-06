from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, SdkBaseModel
from .pagination import Pagination, PaginationDict
from .resolved_peer_group import ResolvedPeerGroup, ResolvedPeerGroupDict
from .safety_benchmark_violation import SafetyBenchmarkViolation, SafetyBenchmarkViolationDict


class SafetyBenchmarkViolationsPage(SdkBaseModel):
    dot_number: Optional[int] = UNSET
    as_of: OptionalNullable[Date] = UNSET
    peer_group: Optional[ResolvedPeerGroup] = UNSET
    """The peer frame the comparison was placed in."""

    violations: Optional[list[SafetyBenchmarkViolation]] = UNSET
    pagination: Optional[Pagination] = UNSET


class SafetyBenchmarkViolationsPageDict(TypedDict):
    dot_number: NotRequired[int]
    as_of: NotRequired[Date | None]
    peer_group: NotRequired[ResolvedPeerGroupDict]
    violations: NotRequired[list[SafetyBenchmarkViolationDict]]
    pagination: NotRequired[PaginationDict]
