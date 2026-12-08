from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGroupMembership(str, Enum):
    AWS_IDENTITY_STORE_DESCRIBE_GROUP_MEMBERSHIP = "AWSIdentityStore.DescribeGroupMembership"

    __str__ = str.__str__


XAmzTargetDescribeGroupMembershipOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGroupMembership | str, open_enum_validator(XAmzTargetDescribeGroupMembership)
]
