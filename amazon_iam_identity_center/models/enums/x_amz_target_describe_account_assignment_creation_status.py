from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAccountAssignmentCreationStatus(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_ACCOUNT_ASSIGNMENT_CREATION_STATUS = "SWBExternalService.DescribeAccountAssignmentCreationStatus"

    __str__ = str.__str__


XAmzTargetDescribeAccountAssignmentCreationStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAccountAssignmentCreationStatus | str,
    open_enum_validator(XAmzTargetDescribeAccountAssignmentCreationStatus),
]
