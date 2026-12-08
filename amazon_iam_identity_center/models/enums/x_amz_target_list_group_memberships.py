from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGroupMemberships(str, Enum):
    AWS_IDENTITY_STORE_LIST_GROUP_MEMBERSHIPS = "AWSIdentityStore.ListGroupMemberships"

    __str__ = str.__str__


XAmzTargetListGroupMembershipsOrStr: TypeAlias = Annotated[
    XAmzTargetListGroupMemberships | str, open_enum_validator(XAmzTargetListGroupMemberships)
]
