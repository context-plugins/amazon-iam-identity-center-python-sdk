from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetGroupMembershipId(str, Enum):
    AWS_IDENTITY_STORE_GET_GROUP_MEMBERSHIP_ID = "AWSIdentityStore.GetGroupMembershipId"

    __str__ = str.__str__


XAmzTargetGetGroupMembershipIdOrStr: TypeAlias = Annotated[
    XAmzTargetGetGroupMembershipId | str, open_enum_validator(XAmzTargetGetGroupMembershipId)
]
