from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Education(SdkBaseModel):
    school: Optional[str] = UNSET
    start_date: Optional[str] = UNSET
    end_date: OptionalNullable[str] = UNSET


class EducationDict(TypedDict):
    school: NotRequired[str]
    start_date: NotRequired[str]
    end_date: NotRequired[str | None]
