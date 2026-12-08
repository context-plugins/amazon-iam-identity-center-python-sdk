from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteApplicationGrant(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_GRANT = "SWBExternalService.DeleteApplicationGrant"

    __str__ = str.__str__


XAmzTargetDeleteApplicationGrantOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteApplicationGrant | str, open_enum_validator(XAmzTargetDeleteApplicationGrant)
]
