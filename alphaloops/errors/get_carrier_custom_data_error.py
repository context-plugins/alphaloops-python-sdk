from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetCarrierCustomDataErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetCarrierCustomDataError:
    def map(self, status_code: int, content: bytes) -> GetCarrierCustomDataErrorBody:
        match status_code:
            case 400 | 401 | 403 | 429 | 503:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_carrier_custom_data_error_mapper: Final[ErrorMapper[GetCarrierCustomDataErrorBody]] = _GetCarrierCustomDataError()
