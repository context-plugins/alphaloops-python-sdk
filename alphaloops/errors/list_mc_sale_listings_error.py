from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error

ListMcSaleListingsErrorBody: TypeAlias = Error | RawError


@dataclass(frozen=True, slots=True)
class _ListMcSaleListingsError:
    def map(self, status_code: int, content: bytes) -> ListMcSaleListingsErrorBody:
        match status_code:
            case 400 | 401 | 429:
                return decode_json[Error](content)
            case _:
                return RawError(status_code, content)


list_mc_sale_listings_error_mapper: Final[ErrorMapper[ListMcSaleListingsErrorBody]] = _ListMcSaleListingsError()
