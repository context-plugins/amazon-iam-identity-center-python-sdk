from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusOperationStatusFilter(str, Enum):
    """Filters the list operations result based on the status attribute."""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


StatusOperationStatusFilterOrStr: TypeAlias = Annotated[
    StatusOperationStatusFilter | str, open_enum_validator(StatusOperationStatusFilter)
]
