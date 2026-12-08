from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplicationAssignmentsForPrincipal(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_APPLICATION_ASSIGNMENTS_FOR_PRINCIPAL = "SWBExternalService.ListApplicationAssignmentsForPrincipal"

    __str__ = str.__str__


XAmzTargetListApplicationAssignmentsForPrincipalOrStr: TypeAlias = Annotated[
    XAmzTargetListApplicationAssignmentsForPrincipal | str,
    open_enum_validator(XAmzTargetListApplicationAssignmentsForPrincipal),
]
