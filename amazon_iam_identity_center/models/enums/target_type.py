from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetType(str, Enum):
    """The entity type for which the assignment will be created."""

    AWS_ACCOUNT = "AWS_ACCOUNT"

    __str__ = str.__str__


TargetTypeOrStr: TypeAlias = Annotated[TargetType | str, open_enum_validator(TargetType)]
