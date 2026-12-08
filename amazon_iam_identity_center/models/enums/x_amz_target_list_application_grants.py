from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplicationGrants(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_APPLICATION_GRANTS = "SWBExternalService.ListApplicationGrants"

    __str__ = str.__str__


XAmzTargetListApplicationGrantsOrStr: TypeAlias = Annotated[
    XAmzTargetListApplicationGrants | str, open_enum_validator(XAmzTargetListApplicationGrants)
]
