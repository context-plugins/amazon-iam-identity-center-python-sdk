from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateInstanceAccessControlAttributeConfiguration(str, Enum):
    SWB_EXTERNAL_SERVICE_CREATE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION = "SWBExternalService.CreateInstanceAccessControlAttributeConfiguration"

    __str__ = str.__str__


XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateInstanceAccessControlAttributeConfiguration | str,
    open_enum_validator(XAmzTargetCreateInstanceAccessControlAttributeConfiguration),
]
