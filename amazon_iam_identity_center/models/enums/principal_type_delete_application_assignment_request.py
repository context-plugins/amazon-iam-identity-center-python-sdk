from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeDeleteApplicationAssignmentRequest(str, Enum):
    """The entity type for which the assignment will be deleted."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeDeleteApplicationAssignmentRequestOrStr: TypeAlias = Annotated[
    PrincipalTypeDeleteApplicationAssignmentRequest | str,
    open_enum_validator(PrincipalTypeDeleteApplicationAssignmentRequest),
]
