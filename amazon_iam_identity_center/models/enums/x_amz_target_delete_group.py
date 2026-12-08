from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteGroup(str, Enum):
    AWS_IDENTITY_STORE_DELETE_GROUP = "AWSIdentityStore.DeleteGroup"

    __str__ = str.__str__


XAmzTargetDeleteGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteGroup | str, open_enum_validator(XAmzTargetDeleteGroup)
]
