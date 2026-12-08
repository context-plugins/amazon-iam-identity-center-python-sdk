from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetApplicationAccessScope(str, Enum):
    SWB_EXTERNAL_SERVICE_GET_APPLICATION_ACCESS_SCOPE = "SWBExternalService.GetApplicationAccessScope"

    __str__ = str.__str__


XAmzTargetGetApplicationAccessScopeOrStr: TypeAlias = Annotated[
    XAmzTargetGetApplicationAccessScope | str, open_enum_validator(XAmzTargetGetApplicationAccessScope)
]
