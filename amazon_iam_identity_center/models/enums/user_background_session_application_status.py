from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserBackgroundSessionApplicationStatus(str, Enum):
    """The status of user background sessions for the application."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


UserBackgroundSessionApplicationStatusOrStr: TypeAlias = Annotated[
    UserBackgroundSessionApplicationStatus | str, open_enum_validator(UserBackgroundSessionApplicationStatus)
]
