from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnInstanceApi(str, Enum):
    SWB_EXTERNAL_SERVICE_CREATE_INSTANCE = "SWBExternalService.CreateInstance"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnInstanceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnInstanceApi | str, open_enum_validator(XAmzTargetAwsSingleSignOnInstanceApi)
]
