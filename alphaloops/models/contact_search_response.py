from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact import Contact, ContactDict
from .pagination import Pagination, PaginationDict


class ContactSearchResponse(SdkBaseModel):
    dot_number: Optional[str] = UNSET
    total_contacts: Optional[int] = UNSET
    contacts: Optional[list[Contact]] = UNSET
    pagination: Optional[Pagination] = UNSET


class ContactSearchResponseDict(TypedDict):
    dot_number: NotRequired[str]
    total_contacts: NotRequired[int]
    contacts: NotRequired[list[ContactDict]]
    pagination: NotRequired[PaginationDict]
