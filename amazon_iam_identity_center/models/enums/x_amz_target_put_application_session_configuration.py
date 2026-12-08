from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutApplicationSessionConfiguration(str, Enum):
    SWB_EXTERNAL_SERVICE_PUT_APPLICATION_SESSION_CONFIGURATION = "SWBExternalService.PutApplicationSessionConfiguration"

    __str__ = str.__str__


XAmzTargetPutApplicationSessionConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutApplicationSessionConfiguration | str,
    open_enum_validator(XAmzTargetPutApplicationSessionConfiguration),
]
