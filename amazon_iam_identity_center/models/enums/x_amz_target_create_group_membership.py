from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateGroupMembership(str, Enum):
    AWS_IDENTITY_STORE_CREATE_GROUP_MEMBERSHIP = "AWSIdentityStore.CreateGroupMembership"

    __str__ = str.__str__


XAmzTargetCreateGroupMembershipOrStr: TypeAlias = Annotated[
    XAmzTargetCreateGroupMembership | str, open_enum_validator(XAmzTargetCreateGroupMembership)
]
