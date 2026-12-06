from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authority_for_sale import AuthorityForSale, AuthorityForSaleDict
from .equipment_for_sale import EquipmentForSale, EquipmentForSaleDict
from .financial_risk import FinancialRisk, FinancialRiskDict
from .fraud_signals import FraudSignals, FraudSignalsDict
from .historical_patterns import HistoricalPatterns, HistoricalPatternsDict
from .recent_activity import RecentActivity, RecentActivityDict


class Signals(SdkBaseModel):
    authority_for_sale: Optional[AuthorityForSale] = UNSET
    equipment_for_sale: Optional[EquipmentForSale] = UNSET
    financial_risk: Optional[FinancialRisk] = UNSET
    fraud_signals: Optional[FraudSignals] = UNSET
    historical_patterns: Optional[HistoricalPatterns] = UNSET
    recent_activity: Optional[RecentActivity] = UNSET


class SignalsDict(TypedDict):
    authority_for_sale: NotRequired[AuthorityForSaleDict]
    equipment_for_sale: NotRequired[EquipmentForSaleDict]
    financial_risk: NotRequired[FinancialRiskDict]
    fraud_signals: NotRequired[FraudSignalsDict]
    historical_patterns: NotRequired[HistoricalPatternsDict]
    recent_activity: NotRequired[RecentActivityDict]
