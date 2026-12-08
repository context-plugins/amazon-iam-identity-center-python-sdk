from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteInstanceAccessControlAttributeConfiguration(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION = "SWBExternalService.DeleteInstanceAccessControlAttributeConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteInstanceAccessControlAttributeConfiguration | str,
    open_enum_validator(XAmzTargetDeleteInstanceAccessControlAttributeConfiguration),
]
