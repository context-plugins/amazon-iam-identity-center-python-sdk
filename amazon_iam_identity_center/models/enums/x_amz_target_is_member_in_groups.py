from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetIsMemberInGroups(str, Enum):
    AWS_IDENTITY_STORE_IS_MEMBER_IN_GROUPS = "AWSIdentityStore.IsMemberInGroups"

    __str__ = str.__str__


XAmzTargetIsMemberInGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetIsMemberInGroups | str, open_enum_validator(XAmzTargetIsMemberInGroups)
]
