from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetCarrierRiskSignalsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetCarrierRiskSignalsError:
    def map(self, status_code: int, content: bytes) -> GetCarrierRiskSignalsErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_carrier_risk_signals_error_mapper: Final[
    ErrorMapper[GetCarrierRiskSignalsErrorBody]
] = _GetCarrierRiskSignalsError()
