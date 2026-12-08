from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteApplicationAccessScope(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_ACCESS_SCOPE = "SWBExternalService.DeleteApplicationAccessScope"

    __str__ = str.__str__


XAmzTargetDeleteApplicationAccessScopeOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteApplicationAccessScope | str, open_enum_validator(XAmzTargetDeleteApplicationAccessScope)
]
