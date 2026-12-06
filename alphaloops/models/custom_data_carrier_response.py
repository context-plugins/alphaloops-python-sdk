from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .custom_data_field import CustomDataField, CustomDataFieldDict


class CustomDataCarrierResponse(SdkBaseModel):
    dot_number: str
    """Echoes the requested value"""

    found: bool
    custom_data: OptionalNullable[dict[str, Any]] = UNSET
    """null when found is false"""

    updated_at: OptionalNullable[RFC3339DateTime] = UNSET
    fields: list[CustomDataField]


class CustomDataCarrierResponseDict(TypedDict):
    dot_number: str
    found: bool
    custom_data: NotRequired[dict[str, Any] | None]
    updated_at: NotRequired[RFC3339DateTime | None]
    fields: list[CustomDataFieldDict]
