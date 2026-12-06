from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

GetInspectionViolationsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _GetInspectionViolationsError:
    def map(self, status_code: int, content: bytes) -> GetInspectionViolationsErrorBody:
        match status_code:
            case 401 | 404 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


get_inspection_violations_error_mapper: Final[
    ErrorMapper[GetInspectionViolationsErrorBody]
] = _GetInspectionViolationsError()
