from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetCarrierInspectionsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetCarrierInspectionsError:
    def map(self, status_code: int, content: bytes) -> GetCarrierInspectionsErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_carrier_inspections_error_mapper: Final[ErrorMapper[GetCarrierInspectionsErrorBody]] = _GetCarrierInspectionsError()
