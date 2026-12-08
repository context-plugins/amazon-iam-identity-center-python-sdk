from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteGroupMembership(str, Enum):
    AWS_IDENTITY_STORE_DELETE_GROUP_MEMBERSHIP = "AWSIdentityStore.DeleteGroupMembership"

    __str__ = str.__str__


XAmzTargetDeleteGroupMembershipOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteGroupMembership | str, open_enum_validator(XAmzTargetDeleteGroupMembership)
]
