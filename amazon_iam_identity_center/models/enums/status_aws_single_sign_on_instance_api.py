from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsSingleSignOnInstanceApi(str, Enum):
    """The status of the instance."""

    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusAwsSingleSignOnInstanceApiOrStr: TypeAlias = Annotated[
    StatusAwsSingleSignOnInstanceApi | str, open_enum_validator(StatusAwsSingleSignOnInstanceApi)
]
