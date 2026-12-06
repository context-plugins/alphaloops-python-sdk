from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Form(SdkBaseModel):
    code: Optional[str] = UNSET
    description: Optional[str] = UNSET


class FormDict(TypedDict):
    code: NotRequired[str]
    description: NotRequired[str]
