from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutInlinePolicyToPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_PUT_INLINE_POLICY_TO_PERMISSION_SET = "SWBExternalService.PutInlinePolicyToPermissionSet"

    __str__ = str.__str__


XAmzTargetPutInlinePolicyToPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetPutInlinePolicyToPermissionSet | str, open_enum_validator(XAmzTargetPutInlinePolicyToPermissionSet)
]
