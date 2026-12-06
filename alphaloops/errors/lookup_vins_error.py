from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

LookupVinsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _LookupVinsError:
    def map(self, status_code: int, content: bytes) -> LookupVinsErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


lookup_vins_error_mapper: Final[ErrorMapper[LookupVinsErrorBody]] = _LookupVinsError()
