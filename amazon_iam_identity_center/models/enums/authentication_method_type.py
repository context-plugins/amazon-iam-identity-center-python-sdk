from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthenticationMethodType(str, Enum):
    """The type of authentication that is used by this method."""

    IAM = "IAM"

    __str__ = str.__str__


AuthenticationMethodTypeOrStr: TypeAlias = Annotated[
    AuthenticationMethodType | str, open_enum_validator(AuthenticationMethodType)
]
