from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplicationAuthenticationMethods(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_APPLICATION_AUTHENTICATION_METHODS = "SWBExternalService.ListApplicationAuthenticationMethods"

    __str__ = str.__str__


XAmzTargetListApplicationAuthenticationMethodsOrStr: TypeAlias = Annotated[
    XAmzTargetListApplicationAuthenticationMethods | str,
    open_enum_validator(XAmzTargetListApplicationAuthenticationMethods),
]
