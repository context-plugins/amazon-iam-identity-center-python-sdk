from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAccountAssignmentDeletionStatus(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_ACCOUNT_ASSIGNMENT_DELETION_STATUS = "SWBExternalService.DescribeAccountAssignmentDeletionStatus"

    __str__ = str.__str__


XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAccountAssignmentDeletionStatus | str,
    open_enum_validator(XAmzTargetDescribeAccountAssignmentDeletionStatus),
]
