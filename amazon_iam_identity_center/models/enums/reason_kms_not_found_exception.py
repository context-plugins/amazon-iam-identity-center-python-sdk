from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonKmsNotFoundException(str, Enum):
    """The reason for the resource not found exception."""

    KMS_NOT_FOUND_EXCEPTION = "KMS_NotFoundException"

    __str__ = str.__str__


ReasonKmsNotFoundExceptionOrStr: TypeAlias = Annotated[
    ReasonKmsNotFoundException | str, open_enum_validator(ReasonKmsNotFoundException)
]
