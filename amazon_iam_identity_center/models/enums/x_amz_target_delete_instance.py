from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteInstance(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_INSTANCE = "SWBExternalService.DeleteInstance"

    __str__ = str.__str__


XAmzTargetDeleteInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteInstance | str, open_enum_validator(XAmzTargetDeleteInstance)
]
