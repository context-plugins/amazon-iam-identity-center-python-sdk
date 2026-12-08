from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonKmsThrottlingException(str, Enum):
    """The reason for the throttling exception."""

    KMS_THROTTLING_EXCEPTION = "KMS_ThrottlingException"

    __str__ = str.__str__


ReasonKmsThrottlingExceptionOrStr: TypeAlias = Annotated[
    ReasonKmsThrottlingException | str, open_enum_validator(ReasonKmsThrottlingException)
]
