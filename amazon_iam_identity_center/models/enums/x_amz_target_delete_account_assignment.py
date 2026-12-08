from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAccountAssignment(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_ACCOUNT_ASSIGNMENT = "SWBExternalService.DeleteAccountAssignment"

    __str__ = str.__str__


XAmzTargetDeleteAccountAssignmentOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAccountAssignment | str, open_enum_validator(XAmzTargetDeleteAccountAssignment)
]
