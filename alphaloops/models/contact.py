from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Contact(SdkBaseModel):
    id: Optional[str] = UNSET
    full_name: Optional[str] = UNSET
    first_name: Optional[str] = UNSET
    last_name: Optional[str] = UNSET
    sex: Optional[str] = UNSET
    job_title: Optional[str] = UNSET
    job_title_role: Optional[str] = UNSET
    job_title_levels: Optional[list[str]] = UNSET
    job_company_name: Optional[str] = UNSET
    job_company_website: Optional[str] = UNSET
    job_company_size: Optional[str] = UNSET
    job_company_industry: Optional[str] = UNSET
    job_start_date: Optional[str] = UNSET
    industry: Optional[str] = UNSET
    linkedin_url: Optional[str] = UNSET
    facebook_url: OptionalNullable[str] = UNSET
    location_name: Optional[str] = UNSET
    location_region: Optional[str] = UNSET
    location_country: Optional[str] = UNSET


class ContactDict(TypedDict):
    id: NotRequired[str]
    full_name: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    sex: NotRequired[str]
    job_title: NotRequired[str]
    job_title_role: NotRequired[str]
    job_title_levels: NotRequired[list[str]]
    job_company_name: NotRequired[str]
    job_company_website: NotRequired[str]
    job_company_size: NotRequired[str]
    job_company_industry: NotRequired[str]
    job_start_date: NotRequired[str]
    industry: NotRequired[str]
    linkedin_url: NotRequired[str]
    facebook_url: NotRequired[str | None]
    location_name: NotRequired[str]
    location_region: NotRequired[str]
    location_country: NotRequired[str]
