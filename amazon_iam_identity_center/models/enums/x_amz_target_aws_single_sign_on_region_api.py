from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnRegionApi(str, Enum):
    SWB_EXTERNAL_SERVICE_ADD_REGION = "SWBExternalService.AddRegion"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnRegionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnRegionApi | str, open_enum_validator(XAmzTargetAwsSingleSignOnRegionApi)
]
