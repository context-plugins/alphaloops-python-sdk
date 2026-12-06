from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortBy(str, Enum):
    EFFECTIVE_DATE = "effective_date"
    INSURANCE_TYPE_CODE = "insurance_type_code"
    BIPD_MAXIMUM_DOLLAR_LIMIT = "bipd_maximum_dollar_limit"
    INSURANCE_COMPANY_NAME = "insurance_company_name"

    __str__ = str.__str__


SortByOrStr: TypeAlias = Annotated[SortBy | str, open_enum_validator(SortBy)]
