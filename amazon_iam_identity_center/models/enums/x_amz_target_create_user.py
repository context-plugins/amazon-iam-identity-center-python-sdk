from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateUser(str, Enum):
    AWS_IDENTITY_STORE_CREATE_USER = "AWSIdentityStore.CreateUser"

    __str__ = str.__str__


XAmzTargetCreateUserOrStr: TypeAlias = Annotated[XAmzTargetCreateUser | str, open_enum_validator(XAmzTargetCreateUser)]
