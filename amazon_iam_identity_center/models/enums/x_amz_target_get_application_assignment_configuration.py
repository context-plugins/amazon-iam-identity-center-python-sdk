from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetApplicationAssignmentConfiguration(str, Enum):
    SWB_EXTERNAL_SERVICE_GET_APPLICATION_ASSIGNMENT_CONFIGURATION = "SWBExternalService.GetApplicationAssignmentConfiguration"

    __str__ = str.__str__


XAmzTargetGetApplicationAssignmentConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetApplicationAssignmentConfiguration | str,
    open_enum_validator(XAmzTargetGetApplicationAssignmentConfiguration),
]
