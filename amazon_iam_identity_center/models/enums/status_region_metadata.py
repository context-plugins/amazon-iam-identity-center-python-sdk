from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRegionMetadata(str, Enum):
    """The current status of the Region. Valid values are ACTIVE (Region is operational), ADDING (Region extension
    workflow is in progress), or REMOVING (Region removal workflow is in progress)."""

    ACTIVE = "ACTIVE"
    ADDING = "ADDING"
    REMOVING = "REMOVING"

    __str__ = str.__str__


StatusRegionMetadataOrStr: TypeAlias = Annotated[StatusRegionMetadata | str, open_enum_validator(StatusRegionMetadata)]
