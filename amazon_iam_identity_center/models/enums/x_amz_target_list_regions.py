from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRegions(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_REGIONS = "SWBExternalService.ListRegions"

    __str__ = str.__str__


XAmzTargetListRegionsOrStr: TypeAlias = Annotated[
    XAmzTargetListRegions | str, open_enum_validator(XAmzTargetListRegions)
]
