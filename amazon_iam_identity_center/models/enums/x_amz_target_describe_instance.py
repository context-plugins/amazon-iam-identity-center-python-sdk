from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeInstance(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_INSTANCE = "SWBExternalService.DescribeInstance"

    __str__ = str.__str__


XAmzTargetDescribeInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeInstance | str, open_enum_validator(XAmzTargetDescribeInstance)
]
