from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePermissionSet(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_PERMISSION_SET = "SWBExternalService.DescribePermissionSet"

    __str__ = str.__str__


XAmzTargetDescribePermissionSetOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePermissionSet | str, open_enum_validator(XAmzTargetDescribePermissionSet)
]
