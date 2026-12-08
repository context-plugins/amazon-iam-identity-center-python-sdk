from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAccountAssignmentDeletionStatus(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENT_DELETION_STATUS = "SWBExternalService.ListAccountAssignmentDeletionStatus"

    __str__ = str.__str__


XAmzTargetListAccountAssignmentDeletionStatusOrStr: TypeAlias = Annotated[
    XAmzTargetListAccountAssignmentDeletionStatus | str,
    open_enum_validator(XAmzTargetListAccountAssignmentDeletionStatus),
]
