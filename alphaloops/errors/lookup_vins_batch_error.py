from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

LookupVinsBatchErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _LookupVinsBatchError:
    def map(self, status_code: int, content: bytes) -> LookupVinsBatchErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


lookup_vins_batch_error_mapper: Final[ErrorMapper[LookupVinsBatchErrorBody]] = _LookupVinsBatchError()
