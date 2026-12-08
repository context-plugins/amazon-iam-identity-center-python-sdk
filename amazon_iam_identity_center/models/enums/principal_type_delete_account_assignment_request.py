from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeDeleteAccountAssignmentRequest(str, Enum):
    """The entity type for which the assignment will be deleted."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeDeleteAccountAssignmentRequestOrStr: TypeAlias = Annotated[
    PrincipalTypeDeleteAccountAssignmentRequest | str, open_enum_validator(PrincipalTypeDeleteAccountAssignmentRequest)
]
