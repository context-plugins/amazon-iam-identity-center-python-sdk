from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetInlinePolicyForPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_GET_INLINE_POLICY_FOR_PERMISSION_SET = "SWBExternalService.GetInlinePolicyForPermissionSet"

    __str__ = str.__str__


XAmzTargetGetInlinePolicyForPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetGetInlinePolicyForPermissionSet | str, open_enum_validator(XAmzTargetGetInlinePolicyForPermissionSet)
]
