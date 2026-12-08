from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_CREATE_PERMISSION_SET = "SWBExternalService.CreatePermissionSet"

    __str__ = str.__str__


XAmzTargetCreatePermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePermissionSet | str, open_enum_validator(XAmzTargetCreatePermissionSet)
]
