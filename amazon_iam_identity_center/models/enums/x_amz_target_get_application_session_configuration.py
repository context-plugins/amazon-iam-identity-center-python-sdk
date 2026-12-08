from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetApplicationSessionConfiguration(str, Enum):
    SWB_EXTERNAL_SERVICE_GET_APPLICATION_SESSION_CONFIGURATION = "SWBExternalService.GetApplicationSessionConfiguration"

    __str__ = str.__str__


XAmzTargetGetApplicationSessionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetApplicationSessionConfiguration | str,
    open_enum_validator(XAmzTargetGetApplicationSessionConfiguration),
]
