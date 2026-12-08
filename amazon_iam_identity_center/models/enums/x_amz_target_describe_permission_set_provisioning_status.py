from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePermissionSetProvisioningStatus(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_PERMISSION_SET_PROVISIONING_STATUS = "SWBExternalService.DescribePermissionSetProvisioningStatus"

    __str__ = str.__str__


XAmzTargetDescribePermissionSetProvisioningStatusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePermissionSetProvisioningStatus | str,
    open_enum_validator(XAmzTargetDescribePermissionSetProvisioningStatus),
]
