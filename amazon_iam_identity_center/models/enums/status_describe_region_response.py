from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeRegionResponse(str, Enum):
    """The current status of the Region. Valid values are ACTIVE (Region is operational), ADDING (Region replication
    workflow is in progress), or REMOVING (Region removal workflow is in progress)."""

    ACTIVE = "ACTIVE"
    ADDING = "ADDING"
    REMOVING = "REMOVING"

    __str__ = str.__str__


StatusDescribeRegionResponseOrStr: TypeAlias = Annotated[
    StatusDescribeRegionResponse | str, open_enum_validator(StatusDescribeRegionResponse)
]
