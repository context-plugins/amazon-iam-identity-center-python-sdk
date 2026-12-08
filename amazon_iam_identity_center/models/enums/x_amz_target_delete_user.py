from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteUser(str, Enum):
    AWS_IDENTITY_STORE_DELETE_USER = "AWSIdentityStore.DeleteUser"

    __str__ = str.__str__


XAmzTargetDeleteUserOrStr: TypeAlias = Annotated[XAmzTargetDeleteUser | str, open_enum_validator(XAmzTargetDeleteUser)]
