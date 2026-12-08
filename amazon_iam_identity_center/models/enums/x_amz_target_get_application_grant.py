from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetApplicationGrant(str, Enum):
    SWB_EXTERNAL_SERVICE_GET_APPLICATION_GRANT = "SWBExternalService.GetApplicationGrant"

    __str__ = str.__str__


XAmzTargetGetApplicationGrantOrStr: TypeAlias = Annotated[
    XAmzTargetGetApplicationGrant | str, open_enum_validator(XAmzTargetGetApplicationGrant)
]
