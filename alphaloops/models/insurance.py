from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Insurance(SdkBaseModel):
    has_bipd_coverage: OptionalNullable[bool] = UNSET
    has_cargo_coverage: OptionalNullable[bool] = UNSET
    has_bond_coverage: OptionalNullable[bool] = UNSET
    bipd_total_coverage: OptionalNullable[float] = UNSET
    bipd_required_amount: OptionalNullable[float] = UNSET
    bipd_primary_insurer: OptionalNullable[str] = UNSET
    bipd_primary_effective_date: OptionalNullable[str] = UNSET
    cargo_insurer: OptionalNullable[str] = UNSET
    cargo_required: OptionalNullable[bool] = UNSET
    bond_required: OptionalNullable[bool] = UNSET


class InsuranceDict(TypedDict):
    has_bipd_coverage: NotRequired[bool | None]
    has_cargo_coverage: NotRequired[bool | None]
    has_bond_coverage: NotRequired[bool | None]
    bipd_total_coverage: NotRequired[float | None]
    bipd_required_amount: NotRequired[float | None]
    bipd_primary_insurer: NotRequired[str | None]
    bipd_primary_effective_date: NotRequired[str | None]
    cargo_insurer: NotRequired[str | None]
    cargo_required: NotRequired[bool | None]
    bond_required: NotRequired[bool | None]
