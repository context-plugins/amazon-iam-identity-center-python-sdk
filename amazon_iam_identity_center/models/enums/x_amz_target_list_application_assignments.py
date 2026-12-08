from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplicationAssignments(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_APPLICATION_ASSIGNMENTS = "SWBExternalService.ListApplicationAssignments"

    __str__ = str.__str__


XAmzTargetListApplicationAssignmentsOrStr: TypeAlias = Annotated[
    XAmzTargetListApplicationAssignments | str, open_enum_validator(XAmzTargetListApplicationAssignments)
]
