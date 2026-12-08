from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListGroups(str, Enum):
    AWS_IDENTITY_STORE_LIST_GROUPS = "AWSIdentityStore.ListGroups"

    __str__ = str.__str__


XAmzTargetListGroupsOrStr: TypeAlias = Annotated[XAmzTargetListGroups | str, open_enum_validator(XAmzTargetListGroups)]
