from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeApplicationProvider(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_APPLICATION_PROVIDER = "SWBExternalService.DescribeApplicationProvider"

    __str__ = str.__str__


XAmzTargetDescribeApplicationProviderOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeApplicationProvider | str, open_enum_validator(XAmzTargetDescribeApplicationProvider)
]
