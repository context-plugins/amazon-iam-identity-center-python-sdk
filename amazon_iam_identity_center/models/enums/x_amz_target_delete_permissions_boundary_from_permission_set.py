from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePermissionsBoundaryFromPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_PERMISSIONS_BOUNDARY_FROM_PERMISSION_SET = "SWBExternalService.DeletePermissionsBoundaryFromPermissionSet"

    __str__ = str.__str__


XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePermissionsBoundaryFromPermissionSet | str,
    open_enum_validator(XAmzTargetDeletePermissionsBoundaryFromPermissionSet),
]
