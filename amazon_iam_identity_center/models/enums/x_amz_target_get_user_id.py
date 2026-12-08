from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetUserId(str, Enum):
    AWS_IDENTITY_STORE_GET_USER_ID = "AWSIdentityStore.GetUserId"

    __str__ = str.__str__


XAmzTargetGetUserIdOrStr: TypeAlias = Annotated[XAmzTargetGetUserId | str, open_enum_validator(XAmzTargetGetUserId)]
