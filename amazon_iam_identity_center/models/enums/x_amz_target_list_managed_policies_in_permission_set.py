from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListManagedPoliciesInPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_MANAGED_POLICIES_IN_PERMISSION_SET = "SWBExternalService.ListManagedPoliciesInPermissionSet"

    __str__ = str.__str__


XAmzTargetListManagedPoliciesInPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetListManagedPoliciesInPermissionSet | str,
    open_enum_validator(XAmzTargetListManagedPoliciesInPermissionSet),
]
