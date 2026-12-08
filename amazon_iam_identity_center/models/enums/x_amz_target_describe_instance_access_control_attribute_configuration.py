from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeInstanceAccessControlAttributeConfiguration(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION = "SWBExternalService.DescribeInstanceAccessControlAttributeConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeInstanceAccessControlAttributeConfiguration | str,
    open_enum_validator(XAmzTargetDescribeInstanceAccessControlAttributeConfiguration),
]
