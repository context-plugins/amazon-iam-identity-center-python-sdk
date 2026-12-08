from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeAwsSingleSignOnOperationsApi(str, Enum):
    """The type of the principal."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeAwsSingleSignOnOperationsApiOrStr: TypeAlias = Annotated[
    PrincipalTypeAwsSingleSignOnOperationsApi | str, open_enum_validator(PrincipalTypeAwsSingleSignOnOperationsApi)
]
