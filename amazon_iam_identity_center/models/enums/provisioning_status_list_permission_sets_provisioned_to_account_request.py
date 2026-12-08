from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProvisioningStatusListPermissionSetsProvisionedToAccountRequest(str, Enum):
    """The status object for the permission set provisioning operation."""

    LATEST_PERMISSION_SET_PROVISIONED = "LATEST_PERMISSION_SET_PROVISIONED"
    LATEST_PERMISSION_SET_NOT_PROVISIONED = "LATEST_PERMISSION_SET_NOT_PROVISIONED"

    __str__ = str.__str__


ProvisioningStatusListPermissionSetsProvisionedToAccountRequestOrStr: TypeAlias = Annotated[
    ProvisioningStatusListPermissionSetsProvisionedToAccountRequest | str,
    open_enum_validator(ProvisioningStatusListPermissionSetsProvisionedToAccountRequest),
]
