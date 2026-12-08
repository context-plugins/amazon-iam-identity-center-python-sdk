from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAccountAssignmentsForPrincipal(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENTS_FOR_PRINCIPAL = "SWBExternalService.ListAccountAssignmentsForPrincipal"

    __str__ = str.__str__


XAmzTargetListAccountAssignmentsForPrincipalOrStr: TypeAlias = Annotated[
    XAmzTargetListAccountAssignmentsForPrincipal | str,
    open_enum_validator(XAmzTargetListAccountAssignmentsForPrincipal),
]
