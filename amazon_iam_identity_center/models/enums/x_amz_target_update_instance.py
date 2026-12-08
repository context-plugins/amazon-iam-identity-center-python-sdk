from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateInstance(str, Enum):
    SWB_EXTERNAL_SERVICE_UPDATE_INSTANCE = "SWBExternalService.UpdateInstance"

    __str__ = str.__str__


XAmzTargetUpdateInstanceOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateInstance | str, open_enum_validator(XAmzTargetUpdateInstance)
]
