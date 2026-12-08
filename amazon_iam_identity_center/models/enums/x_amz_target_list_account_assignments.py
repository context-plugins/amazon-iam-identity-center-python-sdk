from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAccountAssignments(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENTS = "SWBExternalService.ListAccountAssignments"

    __str__ = str.__str__


XAmzTargetListAccountAssignmentsOrStr: TypeAlias = Annotated[
    XAmzTargetListAccountAssignments | str, open_enum_validator(XAmzTargetListAccountAssignments)
]
