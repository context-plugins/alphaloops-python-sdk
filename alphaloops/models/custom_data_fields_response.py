from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_data_field import CustomDataField, CustomDataFieldDict
from .enums.source_integration import SourceIntegrationOrStr


class CustomDataFieldsResponse(SdkBaseModel):
    custom_data_enabled: bool
    source_integration: Optional[SourceIntegrationOrStr] = UNSET
    """Present when enabled"""

    fields: list[CustomDataField]
    total_records: Optional[int] = UNSET
    """Estimated record count (present when enabled)"""

    message: Optional[str] = UNSET
    """Present when not enabled"""


class CustomDataFieldsResponseDict(TypedDict):
    custom_data_enabled: bool
    source_integration: NotRequired[SourceIntegrationOrStr]
    fields: list[CustomDataFieldDict]
    total_records: NotRequired[int]
    message: NotRequired[str]
