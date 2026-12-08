from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeUser(str, Enum):
    AWS_IDENTITY_STORE_DESCRIBE_USER = "AWSIdentityStore.DescribeUser"

    __str__ = str.__str__


XAmzTargetDescribeUserOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeUser | str, open_enum_validator(XAmzTargetDescribeUser)
]
