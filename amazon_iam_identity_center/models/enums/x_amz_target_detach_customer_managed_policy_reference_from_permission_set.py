from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_DETACH_CUSTOMER_MANAGED_POLICY_REFERENCE_FROM_PERMISSION_SET = "SWBExternalService.DetachCustomerManagedPolicyReferenceFromPermissionSet"

    __str__ = str.__str__


XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSet | str,
    open_enum_validator(XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSet),
]
