from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPermissionsBoundaryForPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_GET_PERMISSIONS_BOUNDARY_FOR_PERMISSION_SET = "SWBExternalService.GetPermissionsBoundaryForPermissionSet"

    __str__ = str.__str__


XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetGetPermissionsBoundaryForPermissionSet | str,
    open_enum_validator(XAmzTargetGetPermissionsBoundaryForPermissionSet),
]
