from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetachManagedPolicyFromPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_DETACH_MANAGED_POLICY_FROM_PERMISSION_SET = "SWBExternalService.DetachManagedPolicyFromPermissionSet"

    __str__ = str.__str__


XAmzTargetDetachManagedPolicyFromPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetDetachManagedPolicyFromPermissionSet | str,
    open_enum_validator(XAmzTargetDetachManagedPolicyFromPermissionSet),
]
