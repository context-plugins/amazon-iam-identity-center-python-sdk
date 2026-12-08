from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAttachManagedPolicyToPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_ATTACH_MANAGED_POLICY_TO_PERMISSION_SET = "SWBExternalService.AttachManagedPolicyToPermissionSet"

    __str__ = str.__str__


XAmzTargetAttachManagedPolicyToPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetAttachManagedPolicyToPermissionSet | str,
    open_enum_validator(XAmzTargetAttachManagedPolicyToPermissionSet),
]
