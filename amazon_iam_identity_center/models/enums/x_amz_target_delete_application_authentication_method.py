from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteApplicationAuthenticationMethod(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_AUTHENTICATION_METHOD = "SWBExternalService.DeleteApplicationAuthenticationMethod"

    __str__ = str.__str__


XAmzTargetDeleteApplicationAuthenticationMethodOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteApplicationAuthenticationMethod | str,
    open_enum_validator(XAmzTargetDeleteApplicationAuthenticationMethod),
]
