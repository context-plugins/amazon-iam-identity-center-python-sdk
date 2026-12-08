from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeApplicationAssignment(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_APPLICATION_ASSIGNMENT = "SWBExternalService.DescribeApplicationAssignment"

    __str__ = str.__str__


XAmzTargetDescribeApplicationAssignmentOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeApplicationAssignment | str, open_enum_validator(XAmzTargetDescribeApplicationAssignment)
]
