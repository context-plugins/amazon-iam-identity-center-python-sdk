from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProvisioningStatus(str, Enum):
    """The permission set provisioning status for an Amazon Web Services account."""

    LATEST_PERMISSION_SET_PROVISIONED = "LATEST_PERMISSION_SET_PROVISIONED"
    LATEST_PERMISSION_SET_NOT_PROVISIONED = "LATEST_PERMISSION_SET_NOT_PROVISIONED"

    __str__ = str.__str__


ProvisioningStatusOrStr: TypeAlias = Annotated[ProvisioningStatus | str, open_enum_validator(ProvisioningStatus)]
