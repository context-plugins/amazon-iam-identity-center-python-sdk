from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplicationAccessScopes(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_APPLICATION_ACCESS_SCOPES = "SWBExternalService.ListApplicationAccessScopes"

    __str__ = str.__str__


XAmzTargetListApplicationAccessScopesOrStr: TypeAlias = Annotated[
    XAmzTargetListApplicationAccessScopes | str, open_enum_validator(XAmzTargetListApplicationAccessScopes)
]
