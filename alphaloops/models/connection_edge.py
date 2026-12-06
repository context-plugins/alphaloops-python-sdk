from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionEdge(SdkBaseModel):
    source: Optional[str] = UNSET
    target: Optional[str] = UNSET
    connection_type: Optional[str] = Field(default=UNSET, alias="connectionType")
    """shared_officer, shared_address, shared_phone, shared_email, shared_truck, shared_trailer, shared_surname"""

    shared_count: Optional[int] = Field(default=UNSET, alias="sharedCount")


class ConnectionEdgeDict(TypedDict):
    source: NotRequired[str]
    target: NotRequired[str]
    connection_type: NotRequired[str]
    shared_count: NotRequired[int]
