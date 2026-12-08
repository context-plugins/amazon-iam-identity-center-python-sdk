from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnApplicationAssignmentApi(str, Enum):
    SWB_EXTERNAL_SERVICE_CREATE_APPLICATION_ASSIGNMENT = "SWBExternalService.CreateApplicationAssignment"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnApplicationAssignmentApi | str,
    open_enum_validator(XAmzTargetAwsSingleSignOnApplicationAssignmentApi),
]
