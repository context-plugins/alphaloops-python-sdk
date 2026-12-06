from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity import SeverityOrStr


class RiskTriggeredCombo(SdkBaseModel):
    key: Optional[str] = UNSET
    """Stable combo identifier (e.g. sold_mc_signature_30d)"""

    label: Optional[str] = UNSET
    """Human-readable description"""

    severity: Optional[SeverityOrStr] = UNSET


class RiskTriggeredComboDict(TypedDict):
    key: NotRequired[str]
    label: NotRequired[str]
    severity: NotRequired[SeverityOrStr]
