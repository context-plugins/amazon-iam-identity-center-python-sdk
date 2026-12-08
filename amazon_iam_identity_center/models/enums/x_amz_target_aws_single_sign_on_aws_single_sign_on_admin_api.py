from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApi(str, Enum):
    SWB_EXTERNAL_SERVICE_ATTACH_CUSTOMER_MANAGED_POLICY_REFERENCE_TO_PERMISSION_SET = "SWBExternalService.AttachCustomerManagedPolicyReferenceToPermissionSet"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApi | str,
    open_enum_validator(XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApi),
]
