from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsSingleSignOnRegionApi(str, Enum):
    """The status of the Region after the Add operation. The status is ADDING when the asynchronous workflow is in
    progress and changes to ACTIVE when complete."""

    ACTIVE = "ACTIVE"
    ADDING = "ADDING"
    REMOVING = "REMOVING"

    __str__ = str.__str__


StatusAwsSingleSignOnRegionApiOrStr: TypeAlias = Annotated[
    StatusAwsSingleSignOnRegionApi | str, open_enum_validator(StatusAwsSingleSignOnRegionApi)
]
