from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGroupMembershipsForMember(str, Enum):
    AWS_IDENTITY_STORE_LIST_GROUP_MEMBERSHIPS_FOR_MEMBER = "AWSIdentityStore.ListGroupMembershipsForMember"

    __str__ = str.__str__


XAmzTargetListGroupMembershipsForMemberOrStr: TypeAlias = Annotated[
    XAmzTargetListGroupMembershipsForMember | str, open_enum_validator(XAmzTargetListGroupMembershipsForMember)
]
