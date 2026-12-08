from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplications(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_APPLICATIONS = "SWBExternalService.ListApplications"

    __str__ = str.__str__


XAmzTargetListApplicationsOrStr: TypeAlias = Annotated[
    XAmzTargetListApplications | str, open_enum_validator(XAmzTargetListApplications)
]
