from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Risk(SdkBaseModel):
    overall_level: OptionalNullable[str] = UNSET
    summary: OptionalNullable[str] = UNSET
    fraud_confidence: OptionalNullable[str] = UNSET
    fraud_indicators: OptionalNullable[list[str]] = UNSET
    financial_confidence: OptionalNullable[str] = UNSET
    financial_issues: OptionalNullable[list[str]] = UNSET


class RiskDict(TypedDict):
    overall_level: NotRequired[str | None]
    summary: NotRequired[str | None]
    fraud_confidence: NotRequired[str | None]
    fraud_indicators: NotRequired[list[str] | None]
    financial_confidence: NotRequired[str | None]
    financial_issues: NotRequired[list[str] | None]
