from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .location import Location, LocationDict
from .signals import Signals, SignalsDict


class RiskSignalsResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    carrier_name: OptionalNullable[str] = UNSET
    location: Optional[Location] = UNSET
    risk_score: OptionalNullable[float] = UNSET
    """AI-generated 0–10 risk score"""

    risk_level: Optional[str] = UNSET
    """CRITICAL, HIGH, MEDIUM, LOW, CLEAR, or UNKNOWN"""

    summary: OptionalNullable[str] = UNSET
    generated_at: OptionalNullable[RFC3339DateTime] = UNSET
    cached: OptionalNullable[bool] = UNSET
    summary_available: Optional[bool] = UNSET
    """False when the upstream summary service was unavailable and a carrier-stored fallback was used."""

    signals: Optional[Signals] = UNSET


class RiskSignalsResponseDict(TypedDict):
    dot_number: NotRequired[str]
    carrier_name: NotRequired[str | None]
    location: NotRequired[LocationDict]
    risk_score: NotRequired[float | None]
    risk_level: NotRequired[str]
    summary: NotRequired[str | None]
    generated_at: NotRequired[RFC3339DateTime | None]
    cached: NotRequired[bool | None]
    summary_available: NotRequired[bool]
    signals: NotRequired[SignalsDict]
