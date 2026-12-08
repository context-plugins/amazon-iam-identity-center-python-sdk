from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnApplicationGrantApi(str, Enum):
    SWB_EXTERNAL_SERVICE_PUT_APPLICATION_GRANT = "SWBExternalService.PutApplicationGrant"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnApplicationGrantApi | str,
    open_enum_validator(XAmzTargetAwsSingleSignOnApplicationGrantApi),
]
