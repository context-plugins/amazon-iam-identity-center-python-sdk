from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApplicationProviders(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_APPLICATION_PROVIDERS = "SWBExternalService.ListApplicationProviders"

    __str__ = str.__str__


XAmzTargetListApplicationProvidersOrStr: TypeAlias = Annotated[
    XAmzTargetListApplicationProviders | str, open_enum_validator(XAmzTargetListApplicationProviders)
]
