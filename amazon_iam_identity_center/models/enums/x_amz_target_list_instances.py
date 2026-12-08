from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInstances(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_INSTANCES = "SWBExternalService.ListInstances"

    __str__ = str.__str__


XAmzTargetListInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetListInstances | str, open_enum_validator(XAmzTargetListInstances)
]
