from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutApplicationAssignmentConfiguration(str, Enum):
    SWB_EXTERNAL_SERVICE_PUT_APPLICATION_ASSIGNMENT_CONFIGURATION = "SWBExternalService.PutApplicationAssignmentConfiguration"

    __str__ = str.__str__


XAmzTargetPutApplicationAssignmentConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutApplicationAssignmentConfiguration | str,
    open_enum_validator(XAmzTargetPutApplicationAssignmentConfiguration),
]
