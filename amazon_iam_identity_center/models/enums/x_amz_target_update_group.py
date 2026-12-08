from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateGroup(str, Enum):
    AWS_IDENTITY_STORE_UPDATE_GROUP = "AWSIdentityStore.UpdateGroup"

    __str__ = str.__str__


XAmzTargetUpdateGroupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateGroup | str, open_enum_validator(XAmzTargetUpdateGroup)
]
