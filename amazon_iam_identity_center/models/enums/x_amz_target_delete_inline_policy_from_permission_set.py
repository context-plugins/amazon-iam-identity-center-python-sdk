from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteInlinePolicyFromPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_INLINE_POLICY_FROM_PERMISSION_SET = "SWBExternalService.DeleteInlinePolicyFromPermissionSet"

    __str__ = str.__str__


XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteInlinePolicyFromPermissionSet | str,
    open_enum_validator(XAmzTargetDeleteInlinePolicyFromPermissionSet),
]
