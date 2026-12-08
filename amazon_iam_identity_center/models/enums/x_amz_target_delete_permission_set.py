from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_PERMISSION_SET = "SWBExternalService.DeletePermissionSet"

    __str__ = str.__str__


XAmzTargetDeletePermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePermissionSet | str, open_enum_validator(XAmzTargetDeletePermissionSet)
]
