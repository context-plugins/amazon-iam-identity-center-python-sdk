from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetProvisionPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_PROVISION_PERMISSION_SET = "SWBExternalService.ProvisionPermissionSet"

    __str__ = str.__str__


XAmzTargetProvisionPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetProvisionPermissionSet | str, open_enum_validator(XAmzTargetProvisionPermissionSet)
]
