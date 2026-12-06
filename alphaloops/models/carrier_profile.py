from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .accidents_summary import AccidentsSummary, AccidentsSummaryDict
from .fuel_consumption import FuelConsumption, FuelConsumptionDict
from .growth import Growth, GrowthDict
from .gvwr_classes import GvwrClasses, GvwrClassesDict
from .inspections_summary import InspectionsSummary, InspectionsSummaryDict
from .insurance import Insurance, InsuranceDict
from .physical_address import PhysicalAddress, PhysicalAddressDict
from .risk import Risk, RiskDict
from .technology import Technology, TechnologyDict


class CarrierProfile(SdkBaseModel):
    """Full carrier profile — 68 top-level fields. Every field is requestable by name via the ?fields= projection
    parameter; unknown names return 400 with an unknown-fields message."""

    dot_number: Optional[str] = UNSET
    legal_name: OptionalNullable[str] = UNSET
    dba_name: OptionalNullable[str] = UNSET
    mc_number: OptionalNullable[str] = UNSET
    mx_number: OptionalNullable[str] = UNSET
    ff_number: OptionalNullable[str] = UNSET
    duns_number: OptionalNullable[str] = UNSET
    domain: OptionalNullable[str] = UNSET
    alternative_domain: OptionalNullable[str] = UNSET
    status: OptionalNullable[str] = UNSET
    """Carrier record status, e.g. "Active"
    """

    carrier_type: OptionalNullable[list[str]] = UNSET
    """e.g. ["authorized_for_hire"], ["private_property"]"""

    authority_types: OptionalNullable[list[str]] = UNSET
    """Active authority classes: common, contract, broker"""

    carrier_operation: OptionalNullable[str] = UNSET
    """e.g. "Interstate", "Intrastate Hazmat"
    """

    authority_based_carrier_type: OptionalNullable[str] = UNSET
    operating_authority_status: OptionalNullable[str] = UNSET
    """e.g. "AUTHORIZED", "NOT AUTHORIZED"
    """

    earliest_common_date: OptionalNullable[str] = UNSET
    earliest_contract_date: OptionalNullable[str] = UNSET
    earliest_broker_date: OptionalNullable[str] = UNSET
    property: OptionalNullable[bool] = UNSET
    passenger: OptionalNullable[bool] = UNSET
    household_goods: OptionalNullable[bool] = UNSET
    email_address: OptionalNullable[str] = UNSET
    phone: OptionalNullable[str] = UNSET
    cell_phone: OptionalNullable[str] = UNSET
    fax: OptionalNullable[str] = UNSET
    timezone: OptionalNullable[str] = UNSET
    physical_address: OptionalNullable[PhysicalAddress] = UNSET
    latitude: OptionalNullable[float] = UNSET
    longitude: OptionalNullable[float] = UNSET
    power_units: OptionalNullable[int] = UNSET
    drivers: OptionalNullable[int] = UNSET
    truck_units: OptionalNullable[int] = UNSET
    day_cabs: OptionalNullable[int] = UNSET
    sleeper_cabs: OptionalNullable[int] = UNSET
    owned_trucks: OptionalNullable[int] = UNSET
    total_trailers: OptionalNullable[int] = UNSET
    bus_units: OptionalNullable[int] = UNSET
    avg_truck_age_years: OptionalNullable[float] = UNSET
    growth: OptionalNullable[Growth] = UNSET
    fleet_composition: OptionalNullable[dict[str, int]] = UNSET
    """Predicted fleet by make and model: { MAKE: { MODEL: count } }"""

    gvwr_classes: OptionalNullable[GvwrClasses] = UNSET
    avg_gvwr_class: OptionalNullable[float] = UNSET
    light_trucks: OptionalNullable[int] = UNSET
    heavy_trucks: OptionalNullable[int] = UNSET
    fuel_consumption: OptionalNullable[FuelConsumption] = UNSET
    cargo: OptionalNullable[list[str]] = UNSET
    cargo_type: OptionalNullable[list[str]] = UNSET
    hazmat_threshold: OptionalNullable[bool] = UNSET
    mcs_mileage: OptionalNullable[float] = UNSET
    """Annual mileage from the carrier’s MCS-150 filing"""

    recent_mileage: OptionalNullable[float] = UNSET
    distinct_states_served: OptionalNullable[int] = UNSET
    radius_90pct_miles: OptionalNullable[float] = UNSET
    date_added: OptionalNullable[str] = UNSET
    company_description: OptionalNullable[str] = UNSET
    business_type: OptionalNullable[str] = UNSET
    services: OptionalNullable[list[str]] = UNSET
    company_officers: OptionalNullable[list[str]] = UNSET
    """Officer names"""

    estimated_employees: OptionalNullable[int] = UNSET
    annual_revenue: OptionalNullable[float] = UNSET
    founded_year: OptionalNullable[int] = UNSET
    linkedin_url: OptionalNullable[str] = UNSET
    technology: OptionalNullable[Technology] = UNSET
    top_truckstop_brand: OptionalNullable[str] = UNSET
    safety_rating: OptionalNullable[str] = UNSET
    """FMCSA safety rating, e.g. "Satisfactory"
    """

    risk: OptionalNullable[Risk] = UNSET
    accidents_summary: OptionalNullable[AccidentsSummary] = UNSET
    inspections_summary: OptionalNullable[InspectionsSummary] = UNSET
    """Out-of-service and violation counts live here (nested), not at the top level."""

    insurance: OptionalNullable[Insurance] = UNSET


class CarrierProfileDict(TypedDict):
    dot_number: NotRequired[str]
    legal_name: NotRequired[str | None]
    dba_name: NotRequired[str | None]
    mc_number: NotRequired[str | None]
    mx_number: NotRequired[str | None]
    ff_number: NotRequired[str | None]
    duns_number: NotRequired[str | None]
    domain: NotRequired[str | None]
    alternative_domain: NotRequired[str | None]
    status: NotRequired[str | None]
    carrier_type: NotRequired[list[str] | None]
    authority_types: NotRequired[list[str] | None]
    carrier_operation: NotRequired[str | None]
    authority_based_carrier_type: NotRequired[str | None]
    operating_authority_status: NotRequired[str | None]
    earliest_common_date: NotRequired[str | None]
    earliest_contract_date: NotRequired[str | None]
    earliest_broker_date: NotRequired[str | None]
    property: NotRequired[bool | None]
    passenger: NotRequired[bool | None]
    household_goods: NotRequired[bool | None]
    email_address: NotRequired[str | None]
    phone: NotRequired[str | None]
    cell_phone: NotRequired[str | None]
    fax: NotRequired[str | None]
    timezone: NotRequired[str | None]
    physical_address: NotRequired[PhysicalAddressDict | None]
    latitude: NotRequired[float | None]
    longitude: NotRequired[float | None]
    power_units: NotRequired[int | None]
    drivers: NotRequired[int | None]
    truck_units: NotRequired[int | None]
    day_cabs: NotRequired[int | None]
    sleeper_cabs: NotRequired[int | None]
    owned_trucks: NotRequired[int | None]
    total_trailers: NotRequired[int | None]
    bus_units: NotRequired[int | None]
    avg_truck_age_years: NotRequired[float | None]
    growth: NotRequired[GrowthDict | None]
    fleet_composition: NotRequired[dict[str, int] | None]
    gvwr_classes: NotRequired[GvwrClassesDict | None]
    avg_gvwr_class: NotRequired[float | None]
    light_trucks: NotRequired[int | None]
    heavy_trucks: NotRequired[int | None]
    fuel_consumption: NotRequired[FuelConsumptionDict | None]
    cargo: NotRequired[list[str] | None]
    cargo_type: NotRequired[list[str] | None]
    hazmat_threshold: NotRequired[bool | None]
    mcs_mileage: NotRequired[float | None]
    recent_mileage: NotRequired[float | None]
    distinct_states_served: NotRequired[int | None]
    radius_90pct_miles: NotRequired[float | None]
    date_added: NotRequired[str | None]
    company_description: NotRequired[str | None]
    business_type: NotRequired[str | None]
    services: NotRequired[list[str] | None]
    company_officers: NotRequired[list[str] | None]
    estimated_employees: NotRequired[int | None]
    annual_revenue: NotRequired[float | None]
    founded_year: NotRequired[int | None]
    linkedin_url: NotRequired[str | None]
    technology: NotRequired[TechnologyDict | None]
    top_truckstop_brand: NotRequired[str | None]
    safety_rating: NotRequired[str | None]
    risk: NotRequired[RiskDict | None]
    accidents_summary: NotRequired[AccidentsSummaryDict | None]
    inspections_summary: NotRequired[InspectionsSummaryDict | None]
    insurance: NotRequired[InsuranceDict | None]
