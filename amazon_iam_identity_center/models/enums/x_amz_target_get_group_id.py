from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetGroupId(str, Enum):
    AWS_IDENTITY_STORE_GET_GROUP_ID = "AWSIdentityStore.GetGroupId"

    __str__ = str.__str__


XAmzTargetGetGroupIdOrStr: TypeAlias = Annotated[XAmzTargetGetGroupId | str, open_enum_validator(XAmzTargetGetGroupId)]
