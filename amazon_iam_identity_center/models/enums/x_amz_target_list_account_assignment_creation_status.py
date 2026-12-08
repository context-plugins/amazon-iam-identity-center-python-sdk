from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAccountAssignmentCreationStatus(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENT_CREATION_STATUS = "SWBExternalService.ListAccountAssignmentCreationStatus"

    __str__ = str.__str__


XAmzTargetListAccountAssignmentCreationStatusOrStr: TypeAlias = Annotated[
    XAmzTargetListAccountAssignmentCreationStatus | str,
    open_enum_validator(XAmzTargetListAccountAssignmentCreationStatus),
]
