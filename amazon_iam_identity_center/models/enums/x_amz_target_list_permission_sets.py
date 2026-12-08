from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPermissionSets(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_PERMISSION_SETS = "SWBExternalService.ListPermissionSets"

    __str__ = str.__str__


XAmzTargetListPermissionSetsOrStr: TypeAlias = Annotated[
    XAmzTargetListPermissionSets | str, open_enum_validator(XAmzTargetListPermissionSets)
]
