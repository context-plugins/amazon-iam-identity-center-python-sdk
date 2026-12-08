from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserStatus(str, Enum):
    """The current status of the user account."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


UserStatusOrStr: TypeAlias = Annotated[UserStatus | str, open_enum_validator(UserStatus)]
