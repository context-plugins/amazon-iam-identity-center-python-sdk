from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeListApplicationAssignmentsForPrincipalRequest(str, Enum):
    """Specifies the type of the principal for which you want to retrieve its assignments."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeListApplicationAssignmentsForPrincipalRequestOrStr: TypeAlias = Annotated[
    PrincipalTypeListApplicationAssignmentsForPrincipalRequest | str,
    open_enum_validator(PrincipalTypeListApplicationAssignmentsForPrincipalRequest),
]
