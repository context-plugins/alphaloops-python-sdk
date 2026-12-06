from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.risk_signal_level import RiskSignalLevelOrStr


class AuthorityForSale(SdkBaseModel):
    level: Optional[RiskSignalLevelOrStr] = UNSET
    """Derived severity for a single signal category."""

    subtitle: Optional[str] = UNSET
    evidence_summary: OptionalNullable[str] = UNSET
    mc_sale: OptionalNullable[dict[str, Any]] = UNSET


class AuthorityForSaleDict(TypedDict):
    level: NotRequired[RiskSignalLevelOrStr]
    subtitle: NotRequired[str]
    evidence_summary: NotRequired[str | None]
    mc_sale: NotRequired[dict[str, Any] | None]
