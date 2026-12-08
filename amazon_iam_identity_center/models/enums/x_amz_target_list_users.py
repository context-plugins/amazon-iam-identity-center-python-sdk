from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListUsers(str, Enum):
    AWS_IDENTITY_STORE_LIST_USERS = "AWSIdentityStore.ListUsers"

    __str__ = str.__str__


XAmzTargetListUsersOrStr: TypeAlias = Annotated[XAmzTargetListUsers | str, open_enum_validator(XAmzTargetListUsers)]
