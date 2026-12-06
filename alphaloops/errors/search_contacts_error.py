from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

SearchContactsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _SearchContactsError:
    def map(self, status_code: int, content: bytes) -> SearchContactsErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


search_contacts_error_mapper: Final[ErrorMapper[SearchContactsErrorBody]] = _SearchContactsError()
