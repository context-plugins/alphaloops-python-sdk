from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class CustomDataRecord(SdkBaseModel):
    """One custom-data record. Fields appear only inside custom_data, never at the top level."""

    dot_number: Optional[str] = UNSET
    """Echoes the requested DOT number"""

    custom_data: Optional[dict[str, Any]] = UNSET
    """Only the account’s enabled fields, keyed by field_key. Missing values are null."""

    updated_at: OptionalNullable[RFC3339DateTime] = UNSET
    """When the record was last loaded into AlphaLoops (not real-time CRM state)"""


class CustomDataRecordDict(TypedDict):
    dot_number: NotRequired[str]
    custom_data: NotRequired[dict[str, Any]]
    updated_at: NotRequired[RFC3339DateTime | None]
