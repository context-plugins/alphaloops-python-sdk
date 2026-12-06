from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.risk_signal_level import RiskSignalLevelOrStr


class FraudSignals(SdkBaseModel):
    level: Optional[RiskSignalLevelOrStr] = UNSET
    """Derived severity for a single signal category."""

    subtitle: Optional[str] = UNSET
    is_chameleon: Optional[bool] = UNSET
    confidence: OptionalNullable[str] = UNSET
    indicators: Optional[list[str]] = UNSET
    details: OptionalNullable[str] = UNSET
    relationship_risk_summary: OptionalNullable[str] = UNSET


class FraudSignalsDict(TypedDict):
    level: NotRequired[RiskSignalLevelOrStr]
    subtitle: NotRequired[str]
    is_chameleon: NotRequired[bool]
    confidence: NotRequired[str | None]
    indicators: NotRequired[list[str]]
    details: NotRequired[str | None]
    relationship_risk_summary: NotRequired[str | None]
