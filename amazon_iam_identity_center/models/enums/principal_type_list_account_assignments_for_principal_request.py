from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeListAccountAssignmentsForPrincipalRequest(str, Enum):
    """Specifies the type of the principal."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeListAccountAssignmentsForPrincipalRequestOrStr: TypeAlias = Annotated[
    PrincipalTypeListAccountAssignmentsForPrincipalRequest | str,
    open_enum_validator(PrincipalTypeListAccountAssignmentsForPrincipalRequest),
]
