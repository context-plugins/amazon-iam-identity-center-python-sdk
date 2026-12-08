from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstanceMetadata(str, Enum):
    """The current status of this Identity Center instance."""

    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusInstanceMetadataOrStr: TypeAlias = Annotated[
    StatusInstanceMetadata | str, open_enum_validator(StatusInstanceMetadata)
]
