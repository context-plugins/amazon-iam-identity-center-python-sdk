from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveRegion(str, Enum):
    SWB_EXTERNAL_SERVICE_REMOVE_REGION = "SWBExternalService.RemoveRegion"

    __str__ = str.__str__


XAmzTargetRemoveRegionOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveRegion | str, open_enum_validator(XAmzTargetRemoveRegion)
]
