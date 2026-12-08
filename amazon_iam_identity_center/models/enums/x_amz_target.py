from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    SWB_EXTERNAL_SERVICE_PUT_APPLICATION_ACCESS_SCOPE = "SWBExternalService.PutApplicationAccessScope"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
