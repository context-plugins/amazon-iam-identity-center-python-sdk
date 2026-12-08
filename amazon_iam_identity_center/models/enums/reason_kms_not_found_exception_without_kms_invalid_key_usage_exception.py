from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageException(str, Enum):
    """The reason for the resource not found exception."""

    KMS_NOT_FOUND_EXCEPTION = "KMS_NotFoundException"

    __str__ = str.__str__


ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageExceptionOrStr: TypeAlias = Annotated[
    ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageException | str,
    open_enum_validator(ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageException),
]
