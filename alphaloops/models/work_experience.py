from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class WorkExperience(SdkBaseModel):
    title: Optional[str] = UNSET
    company: Optional[str] = UNSET
    start_date: Optional[str] = UNSET
    end_date: OptionalNullable[str] = UNSET
    is_primary: Optional[bool] = UNSET


class WorkExperienceDict(TypedDict):
    title: NotRequired[str]
    company: NotRequired[str]
    start_date: NotRequired[str]
    end_date: NotRequired[str | None]
    is_primary: NotRequired[bool]
