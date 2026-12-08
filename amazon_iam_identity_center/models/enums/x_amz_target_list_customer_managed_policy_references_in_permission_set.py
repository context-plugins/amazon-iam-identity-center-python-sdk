from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCustomerManagedPolicyReferencesInPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_CUSTOMER_MANAGED_POLICY_REFERENCES_IN_PERMISSION_SET = "SWBExternalService.ListCustomerManagedPolicyReferencesInPermissionSet"

    __str__ = str.__str__


XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetListCustomerManagedPolicyReferencesInPermissionSet | str,
    open_enum_validator(XAmzTargetListCustomerManagedPolicyReferencesInPermissionSet),
]
