from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class Inspection(SdkBaseModel):
    inspection_id: Optional[str] = UNSET
    report_number: Optional[str] = UNSET
    date: Optional[Date] = UNSET
    state: Optional[str] = UNSET
    level: Optional[int] = UNSET
    start_time: Optional[str] = UNSET
    end_time: Optional[str] = UNSET
    location: Optional[str] = UNSET
    facility: Optional[str] = UNSET
    carrier_name: Optional[str] = UNSET
    shipper_name: Optional[str] = UNSET
    gross_vehicle_weight: Optional[int] = UNSET
    violations_total: Optional[int] = UNSET
    driver_violations: Optional[int] = UNSET
    vehicle_violations: Optional[int] = UNSET
    hazmat_violations: Optional[int] = UNSET
    oos_total: Optional[int] = UNSET
    oos_driver: Optional[bool] = UNSET
    oos_vehicle: Optional[bool] = UNSET
    oos_hazmat: Optional[bool] = UNSET
    traffic_enforcement: Optional[bool] = UNSET
    size_weight_enforcement: Optional[bool] = UNSET


class InspectionDict(TypedDict):
    inspection_id: NotRequired[str]
    report_number: NotRequired[str]
    date: NotRequired[Date]
    state: NotRequired[str]
    level: NotRequired[int]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    location: NotRequired[str]
    facility: NotRequired[str]
    carrier_name: NotRequired[str]
    shipper_name: NotRequired[str]
    gross_vehicle_weight: NotRequired[int]
    violations_total: NotRequired[int]
    driver_violations: NotRequired[int]
    vehicle_violations: NotRequired[int]
    hazmat_violations: NotRequired[int]
    oos_total: NotRequired[int]
    oos_driver: NotRequired[bool]
    oos_vehicle: NotRequired[bool]
    oos_hazmat: NotRequired[bool]
    traffic_enforcement: NotRequired[bool]
    size_weight_enforcement: NotRequired[bool]
