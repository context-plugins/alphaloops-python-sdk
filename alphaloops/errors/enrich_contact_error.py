from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

EnrichContactErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _EnrichContactError:
    def map(self, status_code: int, content: bytes) -> EnrichContactErrorBody:
        match status_code:
            case 401 | 402 | 404 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


enrich_contact_error_mapper: Final[ErrorMapper[EnrichContactErrorBody]] = _EnrichContactError()
