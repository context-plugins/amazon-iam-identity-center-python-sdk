from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRemoveRegionResponse(str, Enum):
    """The status of the Region after the remove operation. The status is REMOVING when the asynchronous workflow is in
    progress. The Region record is deleted when the workflow completes."""

    ACTIVE = "ACTIVE"
    ADDING = "ADDING"
    REMOVING = "REMOVING"

    __str__ = str.__str__


StatusRemoveRegionResponseOrStr: TypeAlias = Annotated[
    StatusRemoveRegionResponse | str, open_enum_validator(StatusRemoveRegionResponse)
]
