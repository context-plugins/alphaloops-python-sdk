from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetCarrierInsuranceByMcErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetCarrierInsuranceByMcError:
    def map(self, status_code: int, content: bytes) -> GetCarrierInsuranceByMcErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_carrier_insurance_by_mc_error_mapper: Final[
    ErrorMapper[GetCarrierInsuranceByMcErrorBody]
] = _GetCarrierInsuranceByMcError()
