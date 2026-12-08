from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeGroup(str, Enum):
    AWS_IDENTITY_STORE_DESCRIBE_GROUP = "AWSIdentityStore.DescribeGroup"

    __str__ = str.__str__


XAmzTargetDescribeGroupOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeGroup | str, open_enum_validator(XAmzTargetDescribeGroup)
]
