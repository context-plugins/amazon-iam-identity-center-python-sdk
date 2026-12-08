from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegionScope(str, Enum):
    """Specifies which Amazon Web Services Regions to list IAM Identity Center instances from. Valid values:
    CURRENT_REGION - Lists only the instances in the Region that you call this API from. ALL_REGIONS - Lists the
    instances that the caller owns or that are shared with the caller across all Regions. If you don't specify a value,
    the default is CURRENT_REGION."""

    CURRENT_REGION = "CURRENT_REGION"
    ALL_REGIONS = "ALL_REGIONS"

    __str__ = str.__str__


RegionScopeOrStr: TypeAlias = Annotated[RegionScope | str, open_enum_validator(RegionScope)]
