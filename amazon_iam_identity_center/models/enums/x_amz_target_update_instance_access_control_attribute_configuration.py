from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateInstanceAccessControlAttributeConfiguration(str, Enum):
    SWB_EXTERNAL_SERVICE_UPDATE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION = "SWBExternalService.UpdateInstanceAccessControlAttributeConfiguration"

    __str__ = str.__str__


XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateInstanceAccessControlAttributeConfiguration | str,
    open_enum_validator(XAmzTargetUpdateInstanceAccessControlAttributeConfiguration),
]
