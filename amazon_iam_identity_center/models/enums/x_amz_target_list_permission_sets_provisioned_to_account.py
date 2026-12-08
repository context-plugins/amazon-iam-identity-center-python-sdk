from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPermissionSetsProvisionedToAccount(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_PERMISSION_SETS_PROVISIONED_TO_ACCOUNT = "SWBExternalService.ListPermissionSetsProvisionedToAccount"

    __str__ = str.__str__


XAmzTargetListPermissionSetsProvisionedToAccountOrStr: TypeAlias = Annotated[
    XAmzTargetListPermissionSetsProvisionedToAccount | str,
    open_enum_validator(XAmzTargetListPermissionSetsProvisionedToAccount),
]
