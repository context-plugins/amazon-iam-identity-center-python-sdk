from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutPermissionsBoundaryToPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_PUT_PERMISSIONS_BOUNDARY_TO_PERMISSION_SET = "SWBExternalService.PutPermissionsBoundaryToPermissionSet"

    __str__ = str.__str__


XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetPutPermissionsBoundaryToPermissionSet | str,
    open_enum_validator(XAmzTargetPutPermissionsBoundaryToPermissionSet),
]
