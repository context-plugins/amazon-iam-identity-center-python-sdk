from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPermissionSetProvisioningStatus(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_PERMISSION_SET_PROVISIONING_STATUS = "SWBExternalService.ListPermissionSetProvisioningStatus"

    __str__ = str.__str__


XAmzTargetListPermissionSetProvisioningStatusOrStr: TypeAlias = Annotated[
    XAmzTargetListPermissionSetProvisioningStatus | str,
    open_enum_validator(XAmzTargetListPermissionSetProvisioningStatus),
]
