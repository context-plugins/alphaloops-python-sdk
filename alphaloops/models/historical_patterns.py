from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.risk_signal_level import RiskSignalLevelOrStr
from .risk_triggered_combo import RiskTriggeredCombo, RiskTriggeredComboDict


class HistoricalPatterns(SdkBaseModel):
    level: Optional[RiskSignalLevelOrStr] = UNSET
    """Derived severity for a single signal category."""

    subtitle: Optional[str] = UNSET
    triggered_combos: Optional[list[RiskTriggeredCombo]] = UNSET
    insurance: OptionalNullable[dict[str, Any]] = UNSET
    authority: OptionalNullable[dict[str, Any]] = UNSET
    change_events: OptionalNullable[dict[str, Any]] = UNSET


class HistoricalPatternsDict(TypedDict):
    level: NotRequired[RiskSignalLevelOrStr]
    subtitle: NotRequired[str]
    triggered_combos: NotRequired[list[RiskTriggeredComboDict]]
    insurance: NotRequired[dict[str, Any] | None]
    authority: NotRequired[dict[str, Any] | None]
    change_events: NotRequired[dict[str, Any] | None]
