from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateUser(str, Enum):
    AWS_IDENTITY_STORE_UPDATE_USER = "AWSIdentityStore.UpdateUser"

    __str__ = str.__str__


XAmzTargetUpdateUserOrStr: TypeAlias = Annotated[XAmzTargetUpdateUser | str, open_enum_validator(XAmzTargetUpdateUser)]
