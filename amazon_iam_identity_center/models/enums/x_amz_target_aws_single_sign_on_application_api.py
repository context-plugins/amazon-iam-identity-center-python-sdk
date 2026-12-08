from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnApplicationApi(str, Enum):
    SWB_EXTERNAL_SERVICE_CREATE_APPLICATION = "SWBExternalService.CreateApplication"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnApplicationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnApplicationApi | str, open_enum_validator(XAmzTargetAwsSingleSignOnApplicationApi)
]
