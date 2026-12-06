from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class VinLocation(SdkBaseModel):
    fips: Optional[str] = UNSET
    state_fips: Optional[str] = UNSET
    county_fips: Optional[str] = UNSET
    county_name: Optional[str] = UNSET
    state_abbrev: Optional[str] = UNSET
    latitude: Optional[float] = UNSET
    longitude: Optional[float] = UNSET
    last_seen: Optional[Date] = UNSET
    inspection_count: Optional[int] = UNSET


class VinLocationDict(TypedDict):
    fips: NotRequired[str]
    state_fips: NotRequired[str]
    county_fips: NotRequired[str]
    county_name: NotRequired[str]
    state_abbrev: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
    last_seen: NotRequired[Date]
    inspection_count: NotRequired[int]
