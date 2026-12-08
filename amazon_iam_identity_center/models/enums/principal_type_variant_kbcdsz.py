from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrincipalTypeVariantKbcdsz(str, Enum):
    """The entity type for which the assignment will be created."""

    USER = "USER"
    GROUP = "GROUP"

    __str__ = str.__str__


PrincipalTypeVariantKbcdszOrStr: TypeAlias = Annotated[
    PrincipalTypeVariantKbcdsz | str, open_enum_validator(PrincipalTypeVariantKbcdsz)
]
