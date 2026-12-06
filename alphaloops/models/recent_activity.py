from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.risk_signal_level import RiskSignalLevelOrStr


class RecentActivity(SdkBaseModel):
    level: Optional[RiskSignalLevelOrStr] = UNSET
    """Derived severity for a single signal category."""

    subtitle: Optional[str] = UNSET
    negative_article_count: Optional[int] = UNSET
    article_count: Optional[int] = UNSET


class RecentActivityDict(TypedDict):
    level: NotRequired[RiskSignalLevelOrStr]
    subtitle: NotRequired[str]
    negative_article_count: NotRequired[int]
    article_count: NotRequired[int]
