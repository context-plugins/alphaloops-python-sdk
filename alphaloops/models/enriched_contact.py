from __future__ import annotations

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .credits import Credits, CreditsDict
from .education import Education, EducationDict
from .profile import Profile, ProfileDict
from .work_experience import WorkExperience, WorkExperienceDict


class EnrichedContact(SdkBaseModel):
    """Enriched contact profile with verified emails, phone numbers, work history, education, and social profiles.
    Consumes 1 enrichment credit per new lookup."""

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
    work_email: OptionalNullable[EmailStr] = UNSET
    personal_emails: Optional[list[EmailStr]] = UNSET
    mobile_phone: OptionalNullable[str] = UNSET
    phone_numbers: Optional[list[str]] = UNSET
    linkedin_url: Optional[str] = UNSET
    facebook_url: OptionalNullable[str] = UNSET
    location_name: Optional[str] = UNSET
    location_locality: Optional[str] = UNSET
    location_region: Optional[str] = UNSET
    location_country: Optional[str] = UNSET
    location_geo: Optional[str] = UNSET
    """Lat,lng coordinates"""

    skills: Optional[list[str]] = UNSET
    experience: Optional[list[WorkExperience]] = UNSET
    education: Optional[list[Education]] = UNSET
    profiles: Optional[list[Profile]] = UNSET
    credits: Optional[Credits] = UNSET


class EnrichedContactDict(TypedDict):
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
    work_email: NotRequired[EmailStr | None]
    personal_emails: NotRequired[list[EmailStr]]
    mobile_phone: NotRequired[str | None]
    phone_numbers: NotRequired[list[str]]
    linkedin_url: NotRequired[str]
    facebook_url: NotRequired[str | None]
    location_name: NotRequired[str]
    location_locality: NotRequired[str]
    location_region: NotRequired[str]
    location_country: NotRequired[str]
    location_geo: NotRequired[str]
    skills: NotRequired[list[str]]
    experience: NotRequired[list[WorkExperienceDict]]
    education: NotRequired[list[EducationDict]]
    profiles: NotRequired[list[ProfileDict]]
    credits: NotRequired[CreditsDict]
