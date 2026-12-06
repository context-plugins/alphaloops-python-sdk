from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetCustomDataFieldsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetCustomDataFieldsError:
    def map(self, status_code: int, content: bytes) -> GetCustomDataFieldsErrorBody:
        match status_code:
            case 401 | 429 | 503:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_custom_data_fields_error_mapper: Final[ErrorMapper[GetCustomDataFieldsErrorBody]] = _GetCustomDataFieldsError()
