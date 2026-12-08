from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetApplicationAuthenticationMethod(str, Enum):
    SWB_EXTERNAL_SERVICE_GET_APPLICATION_AUTHENTICATION_METHOD = "SWBExternalService.GetApplicationAuthenticationMethod"

    __str__ = str.__str__


XAmzTargetGetApplicationAuthenticationMethodOrStr: TypeAlias = Annotated[
    XAmzTargetGetApplicationAuthenticationMethod | str,
    open_enum_validator(XAmzTargetGetApplicationAuthenticationMethod),
]
