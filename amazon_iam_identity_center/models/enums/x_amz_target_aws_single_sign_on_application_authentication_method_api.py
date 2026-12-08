from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApi(str, Enum):
    SWB_EXTERNAL_SERVICE_PUT_APPLICATION_AUTHENTICATION_METHOD = "SWBExternalService.PutApplicationAuthenticationMethod"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApi | str,
    open_enum_validator(XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApi),
]
