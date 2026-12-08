from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRegion(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_REGION = "SWBExternalService.DescribeRegion"

    __str__ = str.__str__


XAmzTargetDescribeRegionOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRegion | str, open_enum_validator(XAmzTargetDescribeRegion)
]
