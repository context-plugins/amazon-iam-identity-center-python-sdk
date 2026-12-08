from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateAccountAssignment(str, Enum):
    SWB_EXTERNAL_SERVICE_CREATE_ACCOUNT_ASSIGNMENT = "SWBExternalService.CreateAccountAssignment"

    __str__ = str.__str__


XAmzTargetCreateAccountAssignmentOrStr: TypeAlias = Annotated[
    XAmzTargetCreateAccountAssignment | str, open_enum_validator(XAmzTargetCreateAccountAssignment)
]
