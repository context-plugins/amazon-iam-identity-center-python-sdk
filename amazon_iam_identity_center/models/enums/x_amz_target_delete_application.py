from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteApplication(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_APPLICATION = "SWBExternalService.DeleteApplication"

    __str__ = str.__str__


XAmzTargetDeleteApplicationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteApplication | str, open_enum_validator(XAmzTargetDeleteApplication)
]
