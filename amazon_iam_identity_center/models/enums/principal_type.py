from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalType(str, Enum):
    """The type of the principal assigned to the application."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeOrStr: TypeAlias = Annotated[PrincipalType | str, open_enum_validator(PrincipalType)]
