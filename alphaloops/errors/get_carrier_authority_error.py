from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetCarrierAuthorityErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetCarrierAuthorityError:
    def map(self, status_code: int, content: bytes) -> GetCarrierAuthorityErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_carrier_authority_error_mapper: Final[ErrorMapper[GetCarrierAuthorityErrorBody]] = _GetCarrierAuthorityError()
