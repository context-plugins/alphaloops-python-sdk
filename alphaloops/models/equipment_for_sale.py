from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.risk_signal_level import RiskSignalLevelOrStr


class EquipmentForSale(SdkBaseModel):
    level: Optional[RiskSignalLevelOrStr] = UNSET
    """Derived severity for a single signal category."""

    subtitle: Optional[str] = UNSET
    match_count: Optional[int] = UNSET
    matches: OptionalNullable[list[dict[str, Any]]] = UNSET


class EquipmentForSaleDict(TypedDict):
    level: NotRequired[RiskSignalLevelOrStr]
    subtitle: NotRequired[str]
    match_count: NotRequired[int]
    matches: NotRequired[list[dict[str, Any]] | None]
