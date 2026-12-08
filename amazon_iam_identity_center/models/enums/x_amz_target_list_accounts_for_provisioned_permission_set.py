from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAccountsForProvisionedPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_ACCOUNTS_FOR_PROVISIONED_PERMISSION_SET = "SWBExternalService.ListAccountsForProvisionedPermissionSet"

    __str__ = str.__str__


XAmzTargetListAccountsForProvisionedPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetListAccountsForProvisionedPermissionSet | str,
    open_enum_validator(XAmzTargetListAccountsForProvisionedPermissionSet),
]
