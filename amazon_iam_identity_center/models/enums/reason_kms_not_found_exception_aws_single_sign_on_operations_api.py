from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApi(str, Enum):
    """A string that uniquely identifies a reason for the error."""

    KMS_NOT_FOUND_EXCEPTION = "KMS_NotFoundException"
    KMS_INVALID_KEY_USAGE_EXCEPTION = "KMS_InvalidKeyUsageException"
    KMS_INVALID_STATE_EXCEPTION = "KMS_InvalidStateException"
    KMS_DISABLED_EXCEPTION = "KMS_DisabledException"

    __str__ = str.__str__


ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApiOrStr: TypeAlias = Annotated[
    ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApi | str,
    open_enum_validator(ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApi),
]
