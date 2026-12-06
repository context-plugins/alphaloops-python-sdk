from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class CustomDataField(SdkBaseModel):
    """Descriptor for one account-specific custom data field."""

    field_key: Optional[str] = UNSET
    """Key used inside custom_data objects and in POST /v1/custom-data/lookup field projections"""

    display_name: OptionalNullable[str] = UNSET
    data_type: OptionalNullable[str] = UNSET
    """e.g. number, boolean, text — from the account’s CRM configuration"""


class CustomDataFieldDict(TypedDict):
    field_key: NotRequired[str]
    display_name: NotRequired[str | None]
    data_type: NotRequired[str | None]
