from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomDataLookupRequest(SdkBaseModel):
    dot_numbers: list[str]
    """1-500 DOT numbers; numbers are coerced to strings"""

    fields: Optional[list[str]] = UNSET
    """Optional projection: subset of the account’s field keys. Unknown keys return 400."""


class CustomDataLookupRequestDict(TypedDict):
    dot_numbers: list[str]
    fields: NotRequired[list[str]]
