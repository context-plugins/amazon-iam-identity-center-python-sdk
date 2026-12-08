from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteApplicationAssignment(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_ASSIGNMENT = "SWBExternalService.DeleteApplicationAssignment"

    __str__ = str.__str__


XAmzTargetDeleteApplicationAssignmentOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteApplicationAssignment | str, open_enum_validator(XAmzTargetDeleteApplicationAssignment)
]
