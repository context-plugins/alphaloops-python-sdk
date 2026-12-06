from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel
from .enums.severity_fatal import SeverityFatalOrStr


class Crash(SdkBaseModel):
    crash_id: Optional[str] = UNSET
    report_number: Optional[str] = UNSET
    date: Optional[Date] = UNSET
    state: Optional[str] = UNSET
    city: Optional[str] = UNSET
    location: Optional[str] = UNSET
    fatalities: Optional[int] = UNSET
    injuries: Optional[int] = UNSET
    tow_away: Optional[bool] = UNSET
    hazmat_released: Optional[bool] = UNSET
    severity: Optional[SeverityFatalOrStr] = UNSET
    vehicle_configuration: Optional[str] = UNSET
    cargo_body_type: Optional[str] = UNSET
    road_surface_condition: Optional[str] = UNSET
    trafficway: Optional[str] = UNSET
    weather_condition: Optional[str] = UNSET
    light_condition: Optional[str] = UNSET
    vehicles_in_accident: Optional[int] = UNSET
    truck_or_bus: Optional[str] = UNSET
    gvw_rating: Optional[str] = UNSET
    federal_recordable: Optional[bool] = UNSET


class CrashDict(TypedDict):
    crash_id: NotRequired[str]
    report_number: NotRequired[str]
    date: NotRequired[Date]
    state: NotRequired[str]
    city: NotRequired[str]
    location: NotRequired[str]
    fatalities: NotRequired[int]
    injuries: NotRequired[int]
    tow_away: NotRequired[bool]
    hazmat_released: NotRequired[bool]
    severity: NotRequired[SeverityFatalOrStr]
    vehicle_configuration: NotRequired[str]
    cargo_body_type: NotRequired[str]
    road_surface_condition: NotRequired[str]
    trafficway: NotRequired[str]
    weather_condition: NotRequired[str]
    light_condition: NotRequired[str]
    vehicles_in_accident: NotRequired[int]
    truck_or_bus: NotRequired[str]
    gvw_rating: NotRequired[str]
    federal_recordable: NotRequired[bool]
