from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_UPDATE_PERMISSION_SET = "SWBExternalService.UpdatePermissionSet"

    __str__ = str.__str__


XAmzTargetUpdatePermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePermissionSet | str, open_enum_validator(XAmzTargetUpdatePermissionSet)
]
