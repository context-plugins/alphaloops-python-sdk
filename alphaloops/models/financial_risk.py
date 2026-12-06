from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.risk_signal_level import RiskSignalLevelOrStr


class FinancialRisk(SdkBaseModel):
    level: Optional[RiskSignalLevelOrStr] = UNSET
    """Derived severity for a single signal category."""

    subtitle: Optional[str] = UNSET
    confidence: OptionalNullable[str] = UNSET
    issues: Optional[list[str]] = UNSET
    details: OptionalNullable[str] = UNSET
    source: OptionalNullable[str] = UNSET
    source_domains: Optional[list[str]] = UNSET


class FinancialRiskDict(TypedDict):
    level: NotRequired[RiskSignalLevelOrStr]
    subtitle: NotRequired[str]
    confidence: NotRequired[str | None]
    issues: NotRequired[list[str]]
    details: NotRequired[str | None]
    source: NotRequired[str | None]
    source_domains: NotRequired[list[str]]
