from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonKmsInvalidKeyUsageException(str, Enum):
    """The reason for the validation exception."""

    KMS_INVALID_KEY_USAGE_EXCEPTION = "KMS_InvalidKeyUsageException"
    KMS_INVALID_STATE_EXCEPTION = "KMS_InvalidStateException"
    KMS_DISABLED_EXCEPTION = "KMS_DisabledException"

    __str__ = str.__str__


ReasonKmsInvalidKeyUsageExceptionOrStr: TypeAlias = Annotated[
    ReasonKmsInvalidKeyUsageException | str, open_enum_validator(ReasonKmsInvalidKeyUsageException)
]
